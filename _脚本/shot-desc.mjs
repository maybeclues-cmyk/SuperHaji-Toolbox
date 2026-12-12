// 量一下描述里「空行」实际占多高（跟一行文字比），顺便截图。
import fs from 'node:fs';

const CDP = 'http://127.0.0.1:9222';
const URL = 'http://127.0.0.1:8799/index.html?v=shot2';
const OUT = 'D:\\work\\SuperHaji-Toolbox\\_脚本\\描述截图.png';
const sleep = ms => new Promise(r => setTimeout(r, ms));

const tab = await (await fetch(`${CDP}/json/new?${encodeURIComponent(URL)}`, { method: 'PUT' })).json();
const ws = new WebSocket(tab.webSocketDebuggerUrl);
await new Promise(r => ws.addEventListener('open', r));
let seq = 0;
const pending = new Map();
ws.addEventListener('message', ev => {
  const m = JSON.parse(ev.data);
  if (m.id && pending.has(m.id)) { pending.get(m.id)(m); pending.delete(m.id); }
});
const send = (method, params = {}) => new Promise(res => {
  const i = ++seq; pending.set(i, res);
  ws.send(JSON.stringify({ id: i, method, params }));
});
const evaluate = async expr => (await send('Runtime.evaluate', { expression: expr, awaitPromise: true, returnByValue: true })).result?.result?.value;

await send('Page.enable');
await send('Runtime.enable');
await send('Emulation.setDeviceMetricsOverride', { width: 1280, height: 900, deviceScaleFactor: 1, mobile: false });
await sleep(4000);

const info = await evaluate(`(() => {
  openGift(9001);
  const box = document.querySelector('#modalBody .modal-description');
  if(!box) return null;
  const cs = getComputedStyle(box);
  const gap = box.querySelector('.desc-gap');
  return {
    lineHeight: cs.lineHeight,
    fontSize: cs.fontSize,
    gapH: gap ? getComputedStyle(gap).height : null,
    paras: box.querySelectorAll('.desc-gap').length + 1,
    text: box.innerText.slice(0, 60)
  };
})()`);
console.log(JSON.stringify(info));

const shot = await send('Page.captureScreenshot', { format: 'png' });
fs.writeFileSync(OUT, Buffer.from(shot.result.data, 'base64'));
console.log('截图', OUT);
ws.close();
process.exit(0);
