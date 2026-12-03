// node solo03.js <carpeta_salida> <escala>: PNG y PDF de cada pieza de la propuesta 03
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const [out, esc] = process.argv.slice(2); const s = parseFloat(esc || '4');
  const b = await chromium.launch();
  for (const n of ['portada', 'exterior', 'interior']) {
    const f = 'file://' + path.resolve(`build/solo03_${n}.html`);
    const p = await b.newPage({ viewport: { width: 1800, height: 1300 }, deviceScaleFactor: s });
    await p.goto(f); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(400);
    await (await p.$('.pieza')).screenshot({ path: path.join(out, `${n}.png`) });
    const q = await b.newPage();
    await q.goto(f); await q.evaluate(() => document.fonts.ready); await q.waitForTimeout(300);
    await q.pdf({ path: path.join(out, `${n}.pdf`), printBackground: true, preferCSSPageSize: true });
    await p.close(); await q.close(); console.log('ok', n);
  }
  await b.close();
})();
