// Renders each <section class="slide"> in carousel.html to export/slide-0N.png (1080x1350) plus a preview sheet.
// Usage: node render.js
const {chromium} = require('playwright');
const path = require('path');
const fs = require('fs');
(async () => {
  const out = path.join(__dirname, 'export');
  fs.mkdirSync(out, {recursive: true});
  const b = await chromium.launch();
  const p = await b.newPage({viewport: {width: 1200, height: 1400}});
  await p.goto('file://' + path.join(__dirname, 'carousel.html'));
  await p.evaluate(() => document.fonts.ready);
  await p.waitForTimeout(400);
  const slides = await p.$$('section.slide');
  for (let i = 0; i < slides.length; i++) {
    await slides[i].screenshot({path: path.join(out, `slide-0${i + 1}.png`)});
  }
  await b.close();
  console.log(`rendered ${slides.length} slides`);
})();
