// Real-browser checks for readable tables, scroll controls and themed components.
// Run with playwright-cli run-code --filename=ui_component_polish_review.js from tests/.
async (page) => {
  const failures = [], errors = [];
  const check = (value, name) => { if (!value) failures.push(name); };
  const onError = error => errors.push(error.message);
  page.on('pageerror', onError);
  await page.emulateMedia({ reducedMotion: 'reduce' });
  let tableCases = 0;
  for (const width of [1440, 768, 390, 320]) {
    await page.setViewportSize({ width, height: 1000 });
    await page.goto('http://127.0.0.1:8765/index.html?lang=' + (width < 400 ? 'nl' : 'en') + '&theme=academic-light');
    for (const topic of ['stations', 'contributors', 'schema', 'glossary', 'market']) {
      const picker = page.locator('#atlas-topic-picker');
      if (await picker.getAttribute('open') === null) await picker.locator('summary').click();
      await page.locator('#btn-tab-' + topic).click();
      const panel = page.locator('#tab-' + topic);
      const frame = panel.locator('.table-frame').first();
      const viewport = frame.locator('.table-scroll');
      await frame.scrollIntoViewIfNeeded();
      await page.waitForTimeout(100);
      const layout = await viewport.evaluate(el => {
        const table = el.querySelector('table');
        return { client: el.clientWidth, scroll: el.scrollWidth,
          pageWidth: document.documentElement.scrollWidth, windowWidth: innerWidth,
          clipped: [...table.querySelectorAll('tbody tr:nth-child(-n+3) > td')]
            .filter(cell => cell.scrollWidth > cell.clientWidth + 2)
            .map(cell => cell.textContent.slice(0, 80)),
          headerHeight: table.querySelector('thead').getBoundingClientRect().height,
          headersScoped: [...table.querySelectorAll('th')].every(th => th.scope === 'col') };
      });
      check(layout.scroll > layout.client, topic + ' has readable width at ' + width);
      check(layout.pageWidth <= layout.windowWidth + 2, topic + ' contained at ' + width);
      check(layout.clipped.length === 0, topic + ' clipped cells: ' + layout.clipped.join(';'));
      check(layout.headerHeight < 130, topic + ' readable headings at ' + width);
      check(layout.headersScoped, topic + ' header semantics');
      await frame.locator('[data-table-pan="1"]').click();
      const scrolled = await viewport.evaluate(el => el.scrollLeft);
      check(scrolled > 50, topic + ' scroll arrow at ' + width);
      if (topic === 'stations' && width === 1440) {
        const identity = await viewport.locator('tbody tr:first-child td:first-child').boundingBox();
        const bounds = await viewport.boundingBox();
        check(Math.abs(identity.x - bounds.x) < 3, 'Sticky station identity');
      }
      await viewport.focus();
      await page.keyboard.press('ArrowLeft');
      await page.waitForTimeout(250);
      check(await viewport.evaluate(el => el.scrollLeft) < scrolled, topic + ' keyboard scroll at ' + width);
      await frame.locator('[data-table-pan="-1"]').click();
      if (topic === 'stations') {
        await page.locator('#station-search').fill('Moerdijk');
        check(await page.locator('#station-table-body tr').count() === 1, 'Station search at ' + width);
        await page.locator('#station-table-body .copy-chip').click();
        check(await page.locator('#tab-stations').isVisible(), 'Copy does not activate station row');
        await page.locator('#station-search').fill('');
        check(await page.locator('#station-table-body tr').count() === 119, 'Station reset at ' + width);
      }
      if (width === 1440 || width === 390) await page.screenshot({ path: 'polish3-' + topic + '-' + width + '.png' });
      tableCases++;
    }
  }
  const themes = ['academic-light', 'control-dark'];
  for (const theme of themes) {
    for (const width of [1440, 390]) {
      await page.setViewportSize({ width, height: 1000 });
      await page.goto('http://127.0.0.1:8765/pages/hackathon_winning_ideas.html?theme=' + theme);
      const section = page.locator('#ideas-sec-sim');
      await section.scrollIntoViewIfNeeded();
      const controls = await section.locator('.ideas-chip').evaluateAll(buttons => buttons.map(el => ({
        height: el.getBoundingClientRect().height, width: el.getBoundingClientRect().width,
        font: parseFloat(getComputedStyle(el).fontSize), overflow: el.scrollWidth > el.clientWidth + 2
      })));
      check(controls.every(b => b.height >= 44 && b.width >= 44 && b.font >= 14 && !b.overflow), 'Ideas controls ' + theme + ' ' + width);
      const contrast = await section.evaluate(el => {
        const rgb = value => value.match(/[\d.]+/g).slice(0, 3).map(Number);
        const luminance = colour => rgb(colour).map(c => c / 255).map(c => c <= .04045 ? c / 12.92 : ((c + .055) / 1.055) ** 2.4)
          .reduce((v, c, i) => v + c * [.2126, .7152, .0722][i], 0);
        const fg = luminance(getComputedStyle(el.querySelector('h2')).color);
        const bg = luminance(getComputedStyle(el).backgroundColor);
        return (Math.max(fg, bg) + .05) / (Math.min(fg, bg) + .05);
      });
      check(contrast >= 4.5, 'Ideas heading contrast ' + theme + ' ' + width + ': ' + contrast);
      await page.screenshot({ path: 'polish3-ideas-' + theme + '-' + width + '.png' });
    }
  }
  page.off('pageerror', onError);
  check(errors.length === 0, 'Runtime errors: ' + errors.join(';'));
  if (failures.length) throw new Error(JSON.stringify(failures));
  return { tableCases, themeCases: 4, failures: 0 };
}
