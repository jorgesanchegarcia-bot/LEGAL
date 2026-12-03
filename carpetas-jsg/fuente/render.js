// Uso: node render.js <html> <carpeta_png> <pdf> [escala]
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const [html, outDir, pdf, esc] = process.argv.slice(2);
  const scale = parseFloat(esc || '2');
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1600, height: 1200 }, deviceScaleFactor: scale });
  await page.goto('file://' + path.resolve(html));
  await page.evaluate(() => document.fonts.ready);
  await page.waitForTimeout(400);
  const laminas = await page.$$('.lamina');
  for (let i = 0; i < laminas.length; i++) {
    const f = path.join(outDir, `lamina_${String(i).padStart(2, '0')}.png`);
    await laminas[i].screenshot({ path: f });
  }
  if (pdf && pdf !== '-') {
    const pp = await browser.newPage({ viewport: { width: 1588, height: 1123 }, deviceScaleFactor: 1 });
    await pp.goto('file://' + path.resolve(html));
    await pp.evaluate(() => document.fonts.ready);
    await pp.waitForTimeout(400);
    await pp.pdf({ path: pdf, printBackground: true, preferCSSPageSize: true, scale: 1 });
  }
  console.log('laminas', laminas.length);
  await browser.close();
})();
