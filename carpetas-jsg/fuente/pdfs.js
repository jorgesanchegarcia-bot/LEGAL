// Uso: node pdfs.js <html> <carpeta_salida>  -> un PDF por lamina
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
(async () => {
  const [html, out] = process.argv.slice(2);
  const src = fs.readFileSync(html, 'utf8');
  const [head, body] = src.split('<body>');
  const parts = body.split('<div class="lamina">').slice(1).map(x => '<div class="lamina">' + x.split('</body>')[0]);
  const b = await chromium.launch(); const p = await b.newPage();
  for (let i = 0; i < parts.length; i++) {
    const tmp = path.join(path.dirname(html), `_l${i}.html`);
    fs.writeFileSync(tmp, head + '<body>' + parts[i] + '</body></html>');
    await p.goto('file://' + path.resolve(tmp));
    await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
    await p.pdf({ path: path.join(out, `p${String(i).padStart(2, '0')}.pdf`), printBackground: true, preferCSSPageSize: true });
  }
  await b.close(); console.log('pdfs', parts.length);
})();
