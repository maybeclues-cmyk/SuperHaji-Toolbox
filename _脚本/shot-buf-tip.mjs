// 用 CDP 打开本地工具箱：点开一个带状态的饰品 → 点状态名 → 截图，看气泡长什么样。
import fs from 'node:fs';

const CDP = 'http://127.0.0.1:9222';
const URL = 'http://127.0.0.1:8799/index.html?v=shot';
const OUT = 'D:\\work\\SuperHaji-Toolbox\\_脚本\\气泡截图.png';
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
  const i = ++seq;
  pending.set(i, res);
  ws.send(JSON.stringify({ id: i, method, params }));
});
const evaluate = async expr => {
  const r = await send('Runtime.evaluate', { expression: expr, awaitPromise: true, returnByValue: true });
  return r.result?.result?.value;
};

await send('Page.enable');
await send('Runtime.enable');
await send('Emulation.setDeviceMetricsOverride', { width: 1280, height: 860, deviceScaleFactor: 1, mobile: false });
await sleep(4000);

const picked = await evaluate(`(() => {
  const g = S.gifts.find(x => Object.values(x.descriptions||{}).some(t => /\\[[A-Za-z0-9_]+\\]/.test(t)));
  if(!g) return null;
  openGift(g.id);
  const chip = document.querySelector('#modalBody .status-chip');
  if(chip) chip.click();
  return {id: g.id, name: g.name, chip: chip ? chip.dataset.buf : null,
          open: !!document.querySelector('#bufTip.open')};
})()`);
console.log('选中', JSON.stringify(picked));
await sleep(600);

const shot = await send('Page.captureScreenshot', { format: 'png' });
fs.writeFileSync(OUT, Buffer.from(shot.result.data, 'base64'));
console.log('截图', OUT);
ws.close();
process.exit(0);
