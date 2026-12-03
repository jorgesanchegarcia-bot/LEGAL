// node piezas.js <escala> <html> <png> [<html> <png> ...]: captura el elemento .pieza o .escena de cada HTML
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const [esc, ...pares] = process.argv.slice(2);
  const b = await chromium.launch();
  for (let i = 0; i < pares.length; i += 2) {
    const p = await b.newPage({ viewport: { width: 1600, height: 1200 }, deviceScaleFactor: parseFloat(esc) });
    await p.goto('file://' + path.resolve(pares[i])); await p.evaluate(() => document.fonts.ready);
    await p.evaluate(() => Promise.all([...document.images].map(im => im.decode().catch(() => {}))));
    await p.waitForTimeout(600);
    const el = (await p.$('.escena')) || (await p.$('.pieza'));
    await el.screenshot({ path: pares[i + 1], timeout: 900000, omitBackground: pares[i + 1].includes('_alfa') }); await p.close(); console.log('ok', pares[i + 1]);
  }
  await b.close();
})();
