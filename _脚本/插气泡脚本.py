# -*- coding: utf-8 -*-
"""把状态说明气泡的脚本插到 $ 定义后面。"""
import io, sys
sys.stdout.reconfigure(encoding='utf-8')

p = r'D:\work\SuperHaji-Toolbox\index.html'
t = io.open(p, encoding='utf-8', newline='').read()

anchor = "const $ = id => document.getElementById(id);"
assert anchor in t, '找不到锚点'

JS = anchor + r'''

/* 状态说明气泡：点饰品描述里的状态名弹出来，再点别处收起 */
function showBufTip(chip){
  const el = $('bufTip'); if(!el) return;
  const key = chip.dataset.buf || '';
  const cn = (S.status && S.status[key]) || key;
  const desc = (S.statusDesc && S.statusDesc[key]) || '';
  el.innerHTML = `<div class="buf-tip__head"><img src="Buf/${encodeURIComponent(key)}.webp" onerror="this.style.display='none'">${esc(cn)}</div>`
    + `<div class="buf-tip__body">${desc ? esc(desc) : '<span class="buf-tip__empty">汉化里没有这一条的说明</span>'}</div>`;
  el.style.left = '0px'; el.style.top = '0px';
  el.classList.add('open');
  const r = chip.getBoundingClientRect();
  const tw = el.offsetWidth, th = el.offsetHeight;
  let x = Math.max(10, Math.min(r.left + r.width/2 - tw/2, innerWidth - tw - 10));
  let y = r.bottom + 12;
  if(y + th > innerHeight - 10) y = Math.max(10, r.top - th - 12);
  el.style.left = x + 'px';
  el.style.top = y + 'px';
  el.dataset.buf = key;
}
function hideBufTip(){ const el = $('bufTip'); if(el){ el.classList.remove('open'); el.dataset.buf = ''; } }
document.addEventListener('click', ev => {
  const chip = ev.target.closest && ev.target.closest('.status-chip');
  if(!chip){ hideBufTip(); return; }
  ev.preventDefault();
  ev.stopPropagation();
  const el = $('bufTip');
  if(el && el.classList.contains('open') && el.dataset.buf === chip.dataset.buf){ hideBufTip(); return; }
  showBufTip(chip);
});
addEventListener('scroll', hideBufTip, true);
addEventListener('keydown', e => { if(e.key === 'Escape') hideBufTip(); });'''

t = t.replace(anchor, JS, 1)
io.open(p, 'w', encoding='utf-8', newline='').write(t)
print('插入完成，长度', len(t))
