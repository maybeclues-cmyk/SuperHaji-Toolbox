# -*- coding: utf-8 -*-
"""气泡样式收一收（两圈线更清楚）+ 数据版本号 bump。"""
import io, sys
sys.stdout.reconfigure(encoding='utf-8')

css = r'D:\work\SuperHaji-Toolbox\skin30.css'
t = io.open(css, encoding='utf-8', newline='').read()
t = t.replace('outline: 1px solid rgba(201, 162, 39, .42);', 'outline: 1px solid rgba(201, 162, 39, .55);')
t = t.replace('outline-offset: 4px;', 'outline-offset: 5px;')
t = t.replace('background: rgba(10, 8, 6, .86);', 'background: rgba(10, 8, 6, .9);')
io.open(css, 'w', encoding='utf-8', newline='').write(t)

html = r'D:\work\SuperHaji-Toolbox\index.html'
h = io.open(html, encoding='utf-8', newline='').read()
h = h.replace("const DATA_VER = 'v60';", "const DATA_VER = 'v61';", 1)
io.open(html, 'w', encoding='utf-8', newline='').write(h)
print('css ok, DATA_VER v61:', "'v61'" in h)
