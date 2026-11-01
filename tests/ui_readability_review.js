// Run with playwright-cli run-code --filename=ui_readability_review.js from tests/.
// Real layout checks complement the repository's DOM harness.
// Run npm run build afterwards to normalize any CLI snapshot line endings.
async (page) => {
  const pages = ['index.html', 'pages/start.html', 'pages/energy_market_nl.html',
    'pages/grid_congestion_nl.html', 'pages/congestion_scale_dashboard.html',
    'pages/powerup_drenthe.html', 'pages/hackathon_winning_ideas.html', 'pages/grid_congestion_3d.html'];
  const results = [];
  let errors = [];
  const onError = error => errors.push(error.message);
  page.on('pageerror', onError);
  await page.emulateMedia({ reducedMotion: 'reduce' });
  const scenarios = [
    { width: 1440, lang: 'en-nl', theme: 'academic-light' },
    { width: 390, lang: 'en-nl', theme: 'academic-light' },
    { width: 768, lang: 'nl', theme: 'solar-paper' },
    { width: 320, lang: 'nl', theme: 'control-dark' }
  ];
  for (const { width, lang, theme } of scenarios) {
    await page.setViewportSize({ width, height: 1000 });
    for (const route of pages) {
      errors = [];
      await page.goto('http://127.0.0.1:8765/' + route + '?lang=' + lang + '&theme=' + theme);
      await page.waitForTimeout(600);
      const layout = await page.evaluate(() => {
        const visible = el => el.getBoundingClientRect().width && el.getBoundingClientRect().height;
        const overflowing = [...document.querySelectorAll('main, .container, .card, .tablist, .utility-bar, .bento-in')]
          .filter(visible).filter(el => el.scrollWidth > el.clientWidth + 2)
          .map(el => ({ id: el.id, class: el.className, client: el.clientWidth, scroll: el.scrollWidth }));
        const clippedCards = [...document.querySelectorAll('.bento-in')].filter(visible)
          .filter(el => el.scrollHeight > el.clientHeight + 2)
          .map(el => ({ id: el.parentElement.id, height: el.clientHeight, content: el.scrollHeight }));
        return { title: document.title, bodyFont: getComputedStyle(document.body).fontSize,
          width: innerWidth, documentWidth: document.documentElement.scrollWidth,
          overflowing, clippedCards };
      });
      await page.screenshot({ path: 'ui-review/' + route.split('/').pop().replace('.html', '') + '-' + width + '.png' });
      const menu = page.locator('.workspace-menu');
      await menu.locator('summary').click();
      const panel = await menu.locator('.workspace-menu-panel').boundingBox();
      const menuFits = panel.x >= 0 && panel.x + panel.width <= width;
      await page.keyboard.press('Escape');
      const menuCloses = await menu.getAttribute('open') === null;
      results.push({ route, lang, theme, ...layout, menuFits, menuCloses, errors: [...errors] });
    }
  }
  page.off('pageerror', onError);
  const failures = results.filter(r => r.overflowing.length || r.clippedCards.length ||
    r.errors.length || !r.menuFits || !r.menuCloses);
  if (failures.length) throw new Error(JSON.stringify(failures));
  return { checked: results.length, failures: 0, widths: scenarios.map(s => s.width),
    checks: 'Page overflow, clipped cards, runtime errors, menu bounds and Escape dismissal' };
}
