// From this folder: playwright-cli -s=prep run-code --filename=browser-check.js
// Open the guide on the chosen local server before running; it reuses that URL.
async (page) => {
  const base = page.url().split('#')[0];
  const failures = [], errors = [], checks = [];
  const check = (ok, label) => { checks.push(label); if (!ok) failures.push(label); };
  const errorHandler = error => errors.push(error.message);
  page.on('pageerror', errorHandler);
  await page.emulateMedia({ reducedMotion: 'reduce' });
  for (const width of [1440, 768, 390, 320]) {
    await page.setViewportSize({ width, height: 1000 });
    await page.goto(base);
    for (const slug of ['buurtsynergie', 'don-kompas', 'maatregelpaspoort', 'references']) {
      await page.locator(`#tab-${slug}`).click();
      check(await page.locator('[role="tabpanel"]:visible').count() === 1, `One visible panel: ${slug}, ${width}`);
      check(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 1), `No page overflow: ${slug}, ${width}`);
      check(await page.locator(`#tab-${slug}`).getAttribute('aria-selected') === 'true', `Tab selected: ${slug}, ${width}`);
    }
  }
  await page.setViewportSize({ width: 1440, height: 1000 });
  await page.goto(base);
  await page.screenshot({ path: '../qa/desktop-overview.png' });
  await page.locator('#tab-buurtsynergie').focus();
  await page.keyboard.press('ArrowRight');
  check(await page.locator('#tab-don-kompas').evaluate(el => el === document.activeElement), 'Arrow key changes tab and focus');
  await page.keyboard.press('End');
  check(await page.locator('#tab-references').getAttribute('aria-selected') === 'true', 'End selects references');
  await page.keyboard.press('Home');
  check(await page.locator('#tab-buurtsynergie').getAttribute('aria-selected') === 'true', 'Home selects first tab');
  await page.locator('#panel-buurtsynergie .panel-actions a').click();
  await page.screenshot({ path: '../qa/desktop-shared-capacity.png' });
  await page.locator('#hub-scenario').selectOption('synchronized');
  check(await page.locator('#hub-shift').isDisabled(), 'Synchronized case disables shifting');
  check(await page.evaluate(() => Math.abs(window.IdeaPrep.makeExport('buurtsynergie').result.diversity) < 1e-8), 'Synchronized case displays zero diversity');
  await page.locator('#hub-cap').fill('40');
  check((await page.locator('#hub-note').textContent()).includes('Limit exceeded'), 'Cap violation stays visible');
  await page.locator('#hub-scenario').selectOption('complementary');
  await page.locator('#hub-allocation').selectOption('peak');
  await page.locator('#hub-rate').fill('7.5');   // test value only; the guide supplies no tariff
  check(await page.evaluate(() => { const r = window.IdeaPrep.makeExport('buurtsynergie').result; return r.totalCents > 0 && r.cents.reduce((a, b) => a + b, 0) === r.totalCents; }), 'Visible allocation reconciles with the kW-max charge');
  const [download] = await Promise.all([page.waitForEvent('download'), page.locator('[data-export="buurtsynergie"]').click()]);
  check(download.suggestedFilename() === 'buurtsynergie-example.json', 'Scenario download works');
  await page.locator('#tab-don-kompas').click();
  check(await page.locator('#panel-don-kompas h2').evaluate(el => el.getBoundingClientRect().top >= 0 && el.getBoundingClientRect().top < innerHeight), 'Changing tabs from a deep section returns to the new heading');
  await page.locator('#panel-don-kompas .panel-actions a').click();
  await page.locator('#plan-weight').fill('25');
  check((await page.locator('#plan-results').textContent()).includes('A + C + D'), 'Low preference selects A+C+D');
  await page.locator('#plan-weight').fill('65');
  check((await page.locator('#plan-results').textContent()).includes('A + B + C'), 'Preference reversal selects A+B+C');
  await page.screenshot({ path: '../qa/desktop-planning.png' });
  await page.locator('#plan-budget').fill('0');
  check((await page.locator('#plan-results').textContent()).includes('No packages'), 'Zero budget is explained');
  await page.locator('#plan-budget').fill('120');
  await page.locator('#plan-unknown').check();
  check(await page.evaluate(() => window.IdeaPrep.makeExport('don-kompas').result.best.ids.includes('E')), 'Unknown dependency requires explicit assumption');
  await page.locator('#tab-maatregelpaspoort').click();
  await page.locator('#panel-maatregelpaspoort .panel-actions a').click();
  for (const id of ['HGV', 'ZLH', 'MSKZ']) {
    await page.locator('#station-select').selectOption(id);
    check(await page.evaluate(id => window.IdeaPrep.makeExport('maatregelpaspoort').station.id === id, id), `Station changes: ${id}`);
  }
  await page.locator('#station-select').selectOption('ZLH');
  check(await page.locator('#station-facts').innerText().then(text => text.includes('Zwolle Hessenweg')), 'Zwolle source row shown');
  await page.screenshot({ path: '../qa/desktop-passport.png' });
  await page.locator('input[value="topology"]').uncheck();
  check(await page.evaluate(() => { const packet = window.IdeaPrep.makeExport('maatregelpaspoort'); return packet.requested_evidence.length === 3 && packet.requested_evidence.every(item => item.status === 'requested; not obtained'); }), 'Passport distinguishes requested evidence');
  await page.locator('#panel-maatregelpaspoort [data-reference="S03"]').first().click();
  check(await page.locator('#tab-references').getAttribute('aria-selected') === 'true', 'Source link opens references tab');
  check(await page.locator('#ref-S03').evaluate(el => el === document.activeElement), 'Source link focuses source card');
  await page.goBack();
  check(await page.locator('#tab-maatregelpaspoort').getAttribute('aria-selected') === 'true', 'Browser back restores idea tab');
  await page.goto(base + '#references');
  await page.locator('#reference-search').fill('Fable');
  check(await page.locator('.reference-card:visible').count() === 1, 'Reference search filters cards');
  await page.locator('#reference-search').fill('no-match-123456');
  check(await page.locator('#reference-empty').isVisible(), 'Empty search is explained');
  await page.goto(base + '#ref-S03');
  check(await page.locator('#ref-S03').isVisible(), 'Direct source fragment works');
  await page.locator('#tab-references').click();
  await page.screenshot({ path: '../qa/desktop-references.png' });
  await page.emulateMedia({ media: 'print' });
  check(await page.locator('[role="tabpanel"]:visible').count() === 1, 'Print includes selected panel only');
  await page.emulateMedia({ media: 'screen' });
  await page.setViewportSize({ width: 390, height: 844 });
  await page.goto(base);
  await page.screenshot({ path: '../qa/mobile-overview.png' });
  await page.locator('#panel-buurtsynergie .panel-actions a').click();
  await page.screenshot({ path: '../qa/mobile-example.png' });
  const noScript = await page.context().browser().newContext({ javaScriptEnabled: false });
  const fallback = await noScript.newPage();
  await fallback.goto(base);
  check(await fallback.locator('[role="tabpanel"]:visible').count() === 4, 'Written content remains readable without JavaScript');
  await noScript.close();
  check(errors.length === 0, 'No browser JavaScript errors: ' + errors.join('; '));
  page.off('pageerror', errorHandler);
  console.log(JSON.stringify({ checks: checks.length, failures, errors }));
  if (failures.length) throw new Error(failures.join('\n'));
  return { checks: checks.length, failures, errors };
}
