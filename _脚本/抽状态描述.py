# -*- coding: utf-8 -*-
"""状态说明：优先用 BattleKeywords（游戏里那句原话），没有才退回 Bufs 的短版。"""
import io, json, glob, re, sys, os
sys.stdout.reconfigure(encoding='utf-8')

ROOT = r'D:\work\SuperHaji-Toolbox'
LANG = r'D:\work\Limbus Company\汉化\LimbusCompany_Data\Lang\LLC_zh-CN'
OUT = os.path.join(ROOT, 'data', 'status_desc.json')

gifts = json.load(io.open(os.path.join(ROOT, 'data', 'egogift.json'), encoding='utf-8'))['gifts']


def texts(node):
    if isinstance(node, str):
        yield node
    elif isinstance(node, dict):
        for v in node.values():
            yield from texts(v)
    elif isinstance(node, list):
        for v in node:
            yield from texts(v)


need = set()
for g in gifts:
    for field in ('descriptions', 'simple_descriptions'):
        for t in texts(g.get(field) or {}):
            need.update(re.findall(r'\[([A-Za-z0-9_]+)\]', t))

keywords, bufs = {}, {}
for it in json.load(io.open(os.path.join(LANG, 'BattleKeywords.json'), encoding='utf-8'))['dataList']:
    if it.get('id') and (it.get('desc') or '').strip():
        keywords[it['id']] = it['desc'].strip()
for f in sorted(glob.glob(os.path.join(LANG, 'Bufs*.json'))):
    for it in json.load(io.open(f, encoding='utf-8')).get('dataList', []):
        if it.get('id') and (it.get('desc') or '').strip() and it['id'] not in bufs:
            bufs[it['id']] = it['desc'].strip()

desc = {k: keywords.get(k) or bufs.get(k) for k in sorted(need) if keywords.get(k) or bufs.get(k)}
leftover = [k for k in sorted(need) if k not in desc]
io.open(OUT, 'w', encoding='utf-8', newline='\n').write(json.dumps(desc, ensure_ascii=False, indent=0))
print('需要', len(need), '| 有说明', len(desc),
      '| 其中来自 BattleKeywords', sum(1 for k in desc if keywords.get(k)),
      '| 缺', len(leftover), leftover[:5])
print('|', round(os.path.getsize(OUT) / 1024, 1), 'KB')
print('烧伤 →', desc.get('Combustion'))
print('传授击法 →', desc.get('BongukGiftEnhance'))
