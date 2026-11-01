// Run through playwright-cli run-code --filename=ui_hackathon_fact_check.js from tests/.
async (page) => {
  const failures = [], errors = [];
  const check = (ok, label) => { if (!ok) failures.push(label); };
  const onError = error => errors.push(error.message);
  page.on('pageerror', onError);
  await page.emulateMedia({ reducedMotion: 'reduce' });
  for (const width of [1440, 768, 390, 320]) {
    await page.setViewportSize({ width, height: 1000 });
    await page.goto('http://127.0.0.1:8765/pages/hackathon_winning_ideas.html?lang=' + (width < 400 ? 'nl' : 'en'));
    check(await page.locator('#ideas-panel-votes tr').count() === 10, 'Ten vote rows at ' + width);
    check(await page.locator('#ideas-panel-votes-argon tr').count() === 10, 'Ten Argon vote rows at ' + width);
    check(await page.locator('#ideas-panel-votes-fable tr').count() === 10, 'Ten Fable vote rows at ' + width);
    const result = await page.evaluate(() => {
      const dev = window.IdeasDev;
      const pick = document.getElementById('ideas-kpi-top-pick').textContent;
      const voteRows = document.getElementById('ideas-panel-votes').textContent;
      const argonRows = document.getElementById('ideas-panel-votes-argon').textContent;
      const fableRows = document.getElementById('ideas-panel-votes-fable').textContent;
      const picks = document.getElementById('ideas-panel-picks').textContent;
      const failures = [];
      if (!/Astra panel \(3 reviewers\)/.test(picks) || !/Argon panel \(4 reviewers\)/.test(picks) || !/Fable panel \(1 reviewer, solo\)/.test(picks)) failures.push('Panel picks not distinguished');
      for (const preset of ['overall_winner', 'student_prize', 'design_prize', 'impact_prize', 'blue_ocean', 'partner_pilot']) {
        dev.setPreset(preset);
        if (dev.stats().preset !== preset) failures.push('Missing preset ' + preset);
        if (document.getElementById('ideas-kpi-top-pick').textContent !== pick || document.getElementById('ideas-panel-votes').textContent !== voteRows) failures.push('Fixed vote mutated');
        if (document.getElementById('ideas-panel-votes-argon').textContent !== argonRows) failures.push('Fixed Argon vote mutated');
        if (document.getElementById('ideas-panel-votes-fable').textContent !== fableRows || document.getElementById('ideas-panel-picks').textContent !== picks) failures.push('Fixed Fable vote mutated');
      }
      for (let n = 1; n <= 10; n++) {
        dev.selectIdea('WIN-' + String(n).padStart(2, '0'));
        for (const tab of ['arch', 'sprint', 'video', 'qa']) {
          dev.setTab(tab);
          if (/NaN|undefined|null%|B\/C null/.test(document.getElementById('ideas-blueprint-inspector').textContent)) failures.push('Invalid blueprint value');
        }
      }
      const exp = JSON.parse(dev.export('json', 'all').content);
      if (exp.ranked_ideas.length !== 10 || exp.ranked_ideas.some(i => i.review.ballots.length !== 3 || i.metrics.bc_ratio !== null)) failures.push('Incomplete exported ballots');
      if (!exp.review_panels || exp.review_panels.astra.reviewer_count !== 3 || exp.review_panels.argon.reviewer_count !== 4 || exp.review_panels.fable.reviewer_count !== 1 || exp.ranked_ideas.some(i => !i.review_argon || i.review_argon.ballots.length !== 4 || !i.review_fable || i.review_fable.ballots.length !== 1)) failures.push('Incomplete exported Argon/Fable panel');
      for (const fmt of ['csv', 'md', 'html']) {
        const content = dev.export(fmt, 'all').content;
        if (!content.includes('not winning probability')) failures.push('Missing confidence scope in ' + fmt);
        if (fmt !== 'csv' && (!/Argon panel \(4 reviewers\)/.test(content) || !/Fable panel \(1 reviewer, solo\)/.test(content) || !/Astra panel \(3 reviewers\)/.test(content))) failures.push('Panels not distinguished in ' + fmt);
      }
      const csvHeader = dev.export('csv', 'all').content.split('\n')[0];
      if (!/astra_group_rank/.test(csvHeader) || !/argon_group_rank,argon_support,argon_conditional,argon_oppose/.test(csvHeader) || !/argon_coordinator_vote,argon_critic_vote,argon_skeptic_vote,argon_judge_vote/.test(csvHeader) || !/fable_rank,fable_vote,fable_confidence/.test(csvHeader)) failures.push('CSV lacks separate panel columns');
      dev.setWeights({ knelpunt: 0, arch: 0, impact: 0, mvp: 0, blue: 0 });
      if (document.getElementById('ideas-kpi-top-pick').textContent !== pick) failures.push('Zero weights changed panel');
      if (!JSON.parse(dev.export('json', 'all').content).ranked_ideas.some(i => i.winScore < 60)) failures.push('Artificial score floor remains');
      dev.setPreset('overall_winner'); dev.selectIdea(exp.review_meta.top_pick); dev.setTab('arch');
      return { failures, width: innerWidth, pageWidth: document.documentElement.scrollWidth, checked: dev.stats().checkedCount };
    });
    check(result.failures.length === 0, width + ': ' + result.failures.join('; '));
    check(result.pageWidth <= result.width + 2, 'Ideas overflow at ' + width);
    check(result.checked === 0, 'Checklist pre-approved at ' + width);
    const frame = page.locator('#ideas-sec-panel .table-frame').first();
    const viewport = frame.locator('.table-scroll');
    await frame.scrollIntoViewIfNeeded();
    if (await viewport.evaluate(el => el.scrollWidth > el.clientWidth + 2)) {
      await frame.locator('[data-table-pan="1"]').click();
      check(await viewport.evaluate(el => el.scrollLeft > 20), 'Vote table scroll at ' + width);
      await viewport.evaluate(el => el.scrollLeft = 0);
    }
    await page.locator('.rich-toast').evaluateAll(nodes => nodes.forEach(n => n.remove()));
    if (width === 1440) {
      await page.locator('#ideas-sec-panel').screenshot({ path: '../docs/fact-check/hackathon/rendered/votes-desktop.png' });
      await page.locator('#ideas-quadrant-svg').screenshot({ path: '../docs/fact-check/hackathon/rendered/preference-comparison.png' });
    }
    if (width === 390) await page.screenshot({ path: '../docs/fact-check/hackathon/rendered/votes-mobile.png' });

    await page.goto('http://127.0.0.1:8765/pages/powerup_drenthe.html?lang=en');
    for (const [filter, count] of [['ALL', 3], ['THU', 2], ['FRI', 2], ['BOTH', 1]]) {
      await page.locator('#pu-ttbtn-' + filter).click();
      check(await page.locator('.pu-tt-card').count() === count, 'Public phases ' + filter + ' at ' + width);
    }
    const event = await page.evaluate(() => ({
      text: document.querySelector('main').innerText,
      width: innerWidth, pageWidth: document.documentElement.scrollWidth,
      exports: ['json', 'csv', 'md', 'html'].map(fmt => window.PowerUpDev.export(fmt, 'all').content)
    }));
    check(!/NaN|undefined|null%|Golden Ticket|120s \.MP4|68\.4%/.test(event.text), 'Unsupported event values at ' + width);
    check(event.pageWidth <= event.width + 2, 'Event overflow at ' + width);
    check(event.exports.every(text => !/NaN|null%|undefined/.test(text)), 'Invalid event export at ' + width);
  }
  page.off('pageerror', onError);
  check(errors.length === 0, 'Runtime errors: ' + errors.join('; '));
  if (failures.length) throw new Error(JSON.stringify(failures));
  return { ideas: 10, reviewers: { astra: 3, argon: 4, fable: 1 }, viewportWidths: 4, fixedVoteAndExports: 'passed', eventPhaseFilters: 'passed', failures: 0 };
}
