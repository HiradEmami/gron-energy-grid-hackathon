// Run with playwright-cli run-code --filename=ui_atlas_navigation_review.js from tests/.
async (page) => {
  const failures = [];
  const check = (ok, message) => { if (!ok) failures.push(message); };
  const errors = [];
  const onError = error => errors.push(error.message);
  page.on('pageerror', onError);
  await page.emulateMedia({ reducedMotion: 'reduce' });
  for (const width of [1440, 1024, 900, 768, 390, 320]) {
    await page.setViewportSize({ width, height: 1000 });
    await page.goto('http://127.0.0.1:8765/index.html?lang=en');
    const map = await page.locator('#nl-map-svg').boundingBox();
    check(Math.abs(map.width / map.height - 620 / 720) < 0.002, 'Map aspect ratio at ' + width);
    if (width === 1440) check(map.y < 700, 'Map visible in desktop first viewport');
    const picker = page.locator('#atlas-topic-picker');
    check((await picker.getAttribute('open') !== null) === (width > 900), 'Responsive topic disclosure at ' + width);
  }
  await page.setViewportSize({ width: 390, height: 1000 });
  const picker = page.locator('#atlas-topic-picker');
  const topicIds = await page.locator('.tab-btn').evaluateAll(buttons => buttons.map(button => button.id));
  check(topicIds.length === 10, 'Exactly ten topics');
  for (const id of topicIds) {
    await picker.locator('summary').click();
    const tab = page.locator('#' + id);
    const label = await tab.locator('.ellipsis-guard').textContent();
    await tab.click();
    check(await picker.getAttribute('open') === null, 'Picker closes on selection: ' + id);
    check(await page.locator('#atlas-current-topic').textContent() === label, 'Active topic label: ' + id);
    check(await page.locator('#' + id.replace('btn-', '')).isVisible(), 'Correct panel: ' + id);
    check(await picker.locator('summary').evaluate(el => el === document.activeElement), 'Focus returns to topic summary: ' + id);
    check(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 2), 'No topic overflow: ' + id);
  }
  await picker.locator('summary').click();
  await page.locator('.tab-btn[aria-selected="true"]').focus();
  await page.keyboard.press('Home');
  check(await page.locator('#btn-tab-map').getAttribute('aria-selected') === 'true', 'Home selects first topic');
  check(await picker.getAttribute('open') !== null, 'Keyboard traversal keeps topics open');
  await page.keyboard.press('End');
  check(await page.locator('#btn-tab-congestion').getAttribute('aria-selected') === 'true', 'End selects last topic');
  await page.keyboard.press('Escape');
  check(await picker.getAttribute('open') === null, 'Escape closes topic picker');
  await page.keyboard.press('1');
  check(await page.locator('#tab-map').isVisible(), 'Numeric shortcut selects map');
  await page.keyboard.press('l');
  check(await page.locator('#atlas-current-topic').textContent() === await page.locator('.tab-btn[aria-selected="true"] .ellipsis-guard').textContent(), 'Topic label follows language');

  const modes = [
    ['afname_2026', '20 MW', '10.2'], ['flex_2026_a', '10,000 MWh', '10.6'],
    ['flex_2026_o', '500 MWh', '10.6'], ['enexis_phase', 'Fase 2', '10.4'],
    ['tennet_phase', 'Fase 2', '10.4'], ['opwek_2035', '30 MW', '10.2']
  ];
  for (const [mode, threshold, appendix] of modes) {
    await page.locator('#map-color-mode').selectOption(mode);
    check((await page.locator('#map-legend-high').textContent()).includes(threshold), 'Legend threshold: ' + mode);
    check((await page.locator('#map-legend-title').textContent()).includes(appendix), 'Legend source: ' + mode);
  }
  await page.locator('#toggle-clusters').uncheck();
  check(await page.locator('[data-i18n-html="leg4Html"]').isHidden(), 'Cluster legend follows toggle');
  await page.locator('#toggle-clusters').check();
  await page.locator('#atlas-topic-picker > summary').focus();
  await page.keyboard.press('l');
  await page.locator('#map-color-mode').selectOption('flex_2026_a');
  check((await page.locator('#map-legend-high').textContent()).includes('10.000 MWh'), 'Dutch thousands formatting');
  await page.locator('.map-selection-row [data-action="scroll-to-inspector"]').click();
  const inspector = await page.locator('#map-inspector').boundingBox();
  check(inspector.y >= 0 && inspector.y < 102 && inspector.height > 0, 'Selection details align near viewport top (2px rounding tolerance): ' + inspector.y);

  await page.setViewportSize({ width: 1440, height: 1000 });
  await page.locator('#btn-tab-map').focus();
  await page.setViewportSize({ width: 390, height: 1000 });
  check(await picker.locator('summary').evaluate(el => el === document.activeElement), 'Responsive collapse restores visible focus');
  await page.setViewportSize({ width: 1440, height: 1000 });
  check(await page.locator('.tab-btn[aria-selected="true"]').evaluate(el => el === document.activeElement), 'Responsive expansion restores visible focus');
  await page.setViewportSize({ width: 390, height: 1000 });
  await picker.locator('summary').click();
  await page.locator('.workspace-menu > summary').click();
  await page.keyboard.press('Escape');
  check(await page.locator('.workspace-menu').getAttribute('open') === null, 'Escape closes focused tools menu');
  check(await picker.getAttribute('open') !== null, 'Escape dismisses one layer');
  await page.keyboard.press('Escape');
  check(await picker.getAttribute('open') === null, 'Second Escape closes topic picker');
  page.off('pageerror', onError);
  check(errors.length === 0, 'No runtime errors: ' + errors.join('; '));
  if (failures.length) throw new Error(JSON.stringify(failures));
  return { topics: topicIds.length, metrics: modes.length, viewportWidths: 6, failures: 0 };
}
