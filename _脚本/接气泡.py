# -*- coding: utf-8 -*-
"""接上 skin30（状态说明气泡）：加样式表、加容器、bump PAGE_VER。"""
import io, sys
sys.stdout.reconfigure(encoding='utf-8')

p = r'D:\work\SuperHaji-Toolbox\index.html'
t = io.open(p, encoding='utf-8', newline='').read()

pairs = [
    ('<link rel="stylesheet" href="skin29.css?v=20261212a">',
     '<link rel="stylesheet" href="skin29.css?v=20261212a">\n<link rel="stylesheet" href="skin30.css?v=20261212b">'),
    ('<div class="context-menu" id="ctxMenu"></div>',
     '<div class="context-menu" id="ctxMenu"></div>\n<div class="buf-tip" id="bufTip"></div>'),
    ("const PAGE_VER = '28e';", "const PAGE_VER = '28f';"),
]
for old, new in pairs:
    if old not in t:
        print('没找到：', old[:60])
    t = t.replace(old, new, 1)

io.open(p, 'w', encoding='utf-8', newline='').write(t)
print('skin30:', 'skin30.css' in t, '| bufTip:', 'id="bufTip"' in t, '| 28f:', "'28f'" in t)
