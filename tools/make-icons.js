// Builds the app icons, favicon and social preview image from the cardinal photo.
// Run from anywhere: node tools/make-icons.js   (needs Playwright + Chromium)
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

const R = path.join(__dirname, '..');
const Y = '#FFE066', GOLD = '#9A7400';

// The icon is the app's own cardinal button photo (assets/images/cardinal.webp, 320x320).
// `s` < 1 shrinks it toward the bottom-right corner (where the bird's body runs off the edge) and fills
// the rest with the photo's background color, so the maskable icon keeps the beak and crest inside
// Android's safe zone.
const BG = '#E9DDFA';
const photo = () => 'data:image/webp;base64,' + fs.readFileSync(path.join(R, 'assets/images/cardinal.webp')).toString('base64');
const svg = ({ s = 1, rx = 0 } = {}) => {
  const n = 512 * s, o = 512 - n;
  return `<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" viewBox="0 0 512 512"><defs><clipPath id="r"><rect width="512" height="512" rx="${rx}"/></clipPath></defs><g clip-path="url(#r)"><rect width="512" height="512" fill="${BG}"/><image href="${photo()}" x="${o}" y="${o}" width="${n}" height="${n}"/></g></svg>`;
};

const order = ['dog', 'cat', 'cow', 'pig', 'sheep', 'rooster', 'duck', 'frog', 'owl', 'cardinal', 'bluejay', 'chickadee', 'robin', 'crow', 'dove', 'loon', 'turkey', 'horse', 'wolf', 'bear', 'bee', 'elephant', 'whale', 'dolphin'];
const ring = ['#FF9EB5', '#7CC8F2', '#8FDDB0', '#C6A6F5', '#FFB880', '#6FD3D0'];
const b64 = f => fs.readFileSync(path.join(R, f)).toString('base64');

function ogHtml() {
  const font = b64('assets/fonts/space-mono-latin-700-normal.woff2');
  const pick = ['dog', 'frog', 'cow', 'owl', 'elephant', 'cat', 'duck', 'bear', 'pig'];
  const tiles = pick.map(k => {
    const c = ring[order.indexOf(k) % 6];
    return `<div class="t" style="--c:${c}"><img src="data:image/webp;base64,${b64(`assets/images/${k}.webp`)}"></div>`;
  }).join('');
  return `<!doctype html><html><head><style>
@font-face{font-family:SM;src:url(data:font/woff2;base64,${font}) format("woff2");font-weight:700}
html,body{margin:0;width:1200px;height:630px;background:${Y};overflow:hidden}
body{display:flex;align-items:center;justify-content:space-between;padding:0 80px 0 90px;box-sizing:border-box}
.l{display:flex;flex-direction:column;align-items:flex-start}
.l svg{width:150px;height:150px;margin:0 0 34px;filter:drop-shadow(0 6px 0 rgba(154,116,0,.18))}
h1{margin:0;font:700 84px/1.02 SM,monospace;letter-spacing:.02em;color:${GOLD}}
.g{display:grid;grid-template-columns:repeat(3,128px);gap:34px 26px}
.t{width:128px;height:128px;border-radius:50%;background:#fff;box-shadow:0 0 0 7px #fff,0 11px 0 7px var(--c)}
.t img{width:100%;height:100%;border-radius:50%;display:block}
</style></head><body>
<div class="l"><svg viewBox="0 0 512 512">${svg({ rx: 112 }).replace(/^<svg[^>]*>|<\/svg>$/g, '')}</svg><h1>animal<br>sounds</h1></div>
<div class="g">${tiles}</div>
</body></html>`;
}

(async () => {
  fs.writeFileSync(path.join(R, 'icon.svg'), svg({ rx: 112 }) + '\n');
  fs.writeFileSync(path.join(R, 'favicon.svg'), svg({ rx: 112 }) + '\n');
  const b = await chromium.launch();
  const shot = async (html, w, h, out) => {
    const p = await b.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: 1 });
    await p.setContent(html, { waitUntil: 'load' });
    await p.evaluate(() => document.fonts.ready);
    await p.screenshot({ path: path.join(R, out), omitBackground: true });
    await p.close();
  };
  const sized = (s, n) =>
    `<html><body style="margin:0;background:transparent"><div style="width:${n}px;height:${n}px">${s.replace('width="512" height="512"', `width="${n}" height="${n}"`)}</div></body></html>`;
  await shot(sized(svg(), 180), 180, 180, 'apple-touch-icon.png');   // iOS rounds the corners itself
  await shot(sized(svg({ rx: 112 }), 192), 192, 192, 'icon-192.png');
  await shot(sized(svg({ rx: 112 }), 512), 512, 512, 'icon-512.png');
  await shot(sized(svg({ s: 0.72 }), 512), 512, 512, 'icon-maskable-512.png');
  await shot(sized(svg({ rx: 112 }), 32), 32, 32, 'favicon-32.png');
  await shot(ogHtml(), 1200, 630, 'og.png');
  await b.close();
  console.log('icons + og.png written');
})();
