// Render diagram sources to 1920x1080 PNGs.
// Usage: node docs/video-assets/diagrams/render.js [id ...]   (no ids = all sources)
const fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const dir = __dirname, src = path.join(dir, 'src'), out = path.join(dir, 'png');
const css = fs.readFileSync(path.join(dir, 'style.css'), 'utf8');
(async () => {
  const ids = process.argv.slice(2).length ? process.argv.slice(2) : fs.readdirSync(src).filter(f => f.endsWith('.html')).map(f => f.slice(0, -5));
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 1 });
  for (const id of ids) {
    const body = fs.readFileSync(path.join(src, id + '.html'), 'utf8');
    const overlay = /<!--\s*overlay\s*-->/.test(body);
    await page.setContent(`<!doctype html><html><head><meta charset="utf-8"><style>${css}</style></head><body class="${overlay ? 'overlay' : ''}">${body}</body></html>`);
    await page.screenshot({ path: path.join(out, id + '.png'), omitBackground: overlay });
    const over = await page.evaluate(() => [...document.querySelectorAll('.frame *')].some(e => { const r = e.getBoundingClientRect(); return r.right > 1921 || r.bottom > 1081; }));
    console.log(id + (over ? '  WARNING: content runs off the frame' : ''));
  }
  await browser.close();
})();
