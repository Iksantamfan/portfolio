// Screenshot helper buat portofolio: node shot.cjs <url> <out.png> [css-selector-untuk-scroll] [lebar]
const { execFile } = require('child_process');
const fs = require('fs');
const CHROME = process.env.HOME + '/.cache/ms-playwright/chromium-1255/chrome-linux64/chrome';
const PORT = 9355;
const [,, url, out, selector, width] = process.argv;
const chrome = execFile(CHROME, ['--headless=new', '--disable-gpu', '--no-sandbox', `--remote-debugging-port=${PORT}`, `--window-size=${width || 1440},900`, 'about:blank'], () => {});
function sleep(ms) { return new Promise(r => setTimeout(r, ms)); }
(async () => {
  let targets;
  for (let i = 0; i < 30; i++) { await sleep(500); try { targets = await (await fetch(`http://127.0.0.1:${PORT}/json`)).json(); break; } catch {} }
  const page = targets.find(t => t.type === 'page');
  const ws = new WebSocket(page.webSocketDebuggerUrl);
  let id = 0; const pending = new Map();
  const send = (m, p) => new Promise((res) => { const mid = ++id; pending.set(mid, res); ws.send(JSON.stringify({ id: mid, method: m, params: p })); });
  const errors = [];
  ws.onmessage = (ev) => { const msg = JSON.parse(ev.data); if (msg.id && pending.has(msg.id)) { pending.get(msg.id)(msg.result || msg.error); pending.delete(msg.id); } if (msg.method === 'Runtime.exceptionThrown') errors.push(msg.params.exceptionDetails.text); };
  await new Promise(r => ws.onopen = r);
  await send('Runtime.enable'); await send('Page.enable');
  await send('Page.navigate', { url });
  await sleep(4500);
  const evalJs = async (e) => { const r = await send('Runtime.evaluate', { expression: e, returnByValue: true }); return r && r.result ? r.result.value : JSON.stringify(r); };
  console.log('overflow:', await evalJs('document.documentElement.scrollWidth > window.innerWidth'));
  console.log('hero font loaded:', await evalJs("document.fonts.check('800 40px \"Bricolage Grotesque\"')"));
  if (selector) {
    await evalJs(`document.querySelector('${selector}').scrollIntoView({block:'start'})`);
    await sleep(900);
  } else {
    await evalJs('window.scrollTo(0,0)');
    await sleep(600);
  }
  const s = await send('Page.captureScreenshot', { format: 'png' });
  fs.writeFileSync(out, Buffer.from(s.data, 'base64'));
  console.log('JS ERRORS:', errors.length ? errors : 'none');
  chrome.kill(); process.exit(0);
})().catch(e => { console.error('FAIL', e); chrome.kill(); process.exit(1); });
