// node imprenta.js <carpeta>: PDF vectorial y vista previa de los pliegos de imprenta
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const [out] = process.argv.slice(2); const b = await chromium.launch();
  for (const n of ['anverso', 'reverso', 'portada', 'contraportada']) {
    const f = 'file://' + path.resolve(`build/imprenta03_${n}.html`);
    const q = await b.newPage(); await q.goto(f); await q.evaluate(() => document.fonts.ready); await q.waitForTimeout(400);
    await q.pdf({ path: path.join(out, `${n}.pdf`), printBackground: true, preferCSSPageSize: true });
    const p = await b.newPage({ viewport: { width: 1900, height: 1800 }, deviceScaleFactor: 1 });
    await p.goto(f); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(400);
    await (await p.$('.pieza')).screenshot({ path: path.join(out, `${n}_vista.png`) });
    await q.close(); await p.close(); console.log('ok', n);
  }
  await b.close();
})();
