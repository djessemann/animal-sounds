// Builds the app icons, favicon and social preview image from the SVG mark below.
// Run from anywhere: node tools/make-icons.js   (needs Playwright + Chromium)
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

const R = path.join(__dirname, '..');
const Y = '#FFE066', GOLD = '#9A7400', PINK = '#FF9EB5', PINK_IN = '#FFDAE3';

// The mark: an app button with bear ears and a sound wave. `s` scales it around the center
// (smaller for the maskable icon so the ears stay inside Android's safe zone).
function mark(s = 1) {
  return `<g transform="translate(256 256) scale(${s}) translate(-256 -256)">
<g fill="${PINK}"><circle cx="150" cy="168" r="62"/><circle cx="362" cy="168" r="62"/><circle cx="256" cy="290" r="150"/></g>
<g fill="#fff"><circle cx="150" cy="152" r="62"/><circle cx="362" cy="152" r="62"/><circle cx="256" cy="274" r="150"/></g>
<g fill="${PINK_IN}"><circle cx="150" cy="152" r="46"/><circle cx="362" cy="152" r="46"/><circle cx="256" cy="274" r="134"/></g>
<path d="M 164,280 C 184,210 206,350 236,246 C 262,160 278,368 304,254 C 318,204 334,322 348,278" fill="none" stroke="${GOLD}" stroke-width="24" stroke-linecap="round"/>
</g>`;
}
const svg = ({ s = 1, rx = 0 } = {}) =>
  `<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" viewBox="0 0 512 512"><rect width="512" height="512" rx="${rx}" fill="${Y}"/>${mark(s)}</svg>`;

const order = ['dog', 'cat', 'cow', 'pig', 'sheep', 'rooster', 'duck', 'frog', 'owl', 'cardinal', 'bluejay', 'chickadee', 'robin', 'crow', 'dove', 'loon', 'turkey', 'horse', 'wolf', 'bear', 'bee', 'elephant', 'whale', 'dolphin'];
const ring = ['#FF9EB5', '#7CC8F2', '#8FDDB0', '#C6A6F5', '#FFB880', '#6FD3D0'];
const b64 = f => fs.readFileSync(path.join(R, f)).toString('base64');

function ogHtml() {
  const font = b64('assets/fonts/space-mono-latin-700-normal.woff2');
  const pick = ['dog', 'frog', 'cow', 'owl', 'elephant', 'cat', 'duck', 'bear', 'cardinal'];
  const tiles = pick.map(k => {
    const c = ring[order.indexOf(k) % 6];
    return `<div class="t" style="--c:${c}"><img src="data:image/webp;base64,${b64(`assets/images/${k}.webp`)}"></div>`;
  }).join('');
  return `<!doctype html><html><head><style>
@font-face{font-family:SM;src:url(data:font/woff2;base64,${font}) format("woff2");font-weight:700}
html,body{margin:0;width:1200px;height:630px;background:${Y};overflow:hidden}
body{display:flex;align-items:center;justify-content:space-between;padding:0 80px 0 90px;box-sizing:border-box}
.l{display:flex;flex-direction:column;align-items:flex-start}
.l svg{width:150px;height:150px;margin:0 0 26px -16px}
h1{margin:0;font:700 76px/1.02 SM,monospace;letter-spacing:.02em;color:${GOLD}}
p{margin:26px 0 0;font:700 25px/1.4 SM,monospace;letter-spacing:.03em;color:#B8921A}
.g{display:grid;grid-template-columns:repeat(3,128px);gap:34px 26px}
.t{width:128px;height:128px;border-radius:50%;background:#fff;box-shadow:0 0 0 7px #fff,0 11px 0 7px var(--c)}
.t img{width:100%;height:100%;border-radius:50%;display:block}
</style></head><body>
<div class="l"><svg viewBox="0 0 512 512">${mark(1)}</svg><h1>animal<br>sounds</h1><p>tap a photo · hear the animal<br>24 animals · works offline</p></div>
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
  await shot(sized(svg({ s: 0.84 }), 512), 512, 512, 'icon-maskable-512.png');
  await shot(sized(svg({ rx: 112 }), 32), 32, 32, 'favicon-32.png');
  await shot(ogHtml(), 1200, 630, 'og.png');
  await b.close();
  console.log('icons + og.png written');
})();
