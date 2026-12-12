# -*- coding: utf-8 -*-
"""只留饰品描述里真正引用到的状态，生成 data/status_desc.json。"""
import io, json, glob, re, sys, os
sys.stdout.reconfigure(encoding='utf-8')

ROOT = r'D:\work\SuperHaji-Toolbox'
SRC = r'D:\work\Limbus Company\汉化\LimbusCompany_Data\Lang\LLC_zh-CN\Bufs*.json'
OUT = os.path.join(ROOT, 'data', 'status_desc.json')

gifts = json.load(io.open(os.path.join(ROOT, 'data', 'egogift.json'), encoding='utf-8'))['gifts']
need = set()


def texts(node):
    """描述字段有时是 dict，有时是字符串列表，全兜住。"""
    if isinstance(node, str):
        yield node
    elif isinstance(node, dict):
        for v in node.values():
            yield from texts(v)
    elif isinstance(node, list):
        for v in node:
            yield from texts(v)


for g in gifts:
    for field in ('descriptions', 'simple_descriptions'):
        for t in texts(g.get(field) or {}):
            need.update(re.findall(r'\[([A-Za-z0-9_]+)\]', t))

desc = {}
for f in sorted(glob.glob(SRC)):
    for it in json.load(io.open(f, encoding='utf-8')).get('dataList', []):
        i, d = it.get('id'), (it.get('desc') or '').strip()
        if i and d and i in need:
            desc[i] = d

io.open(OUT, 'w', encoding='utf-8', newline='\n').write(json.dumps(desc, ensure_ascii=False, indent=0))
print('引用到的状态', len(need), '| 有描述的', len(desc),
      '|', round(os.path.getsize(OUT) / 1024, 1), 'KB')
