#!/usr/bin/env python3
"""生成 App X Shell 各产品的标志、字标组合和应用图标（SVG）。
用法：python3 gen.py products.json 输出目录
规则见 brand/README.md：
- 左壳永远是墨色（ink）。
- 右壳换色：母品牌用中性灰（整体只有黑白灰），每个壳用自己的一种纯色。
- 不用渐变，标志中间不放任何符号。
应用图标有三种样式，用户可以在应用里自己换：
- 字母胶囊 `<id>-app-capsule`（默认）：白底，墨色胶囊，左边首字母，右边一颗产品色的灯。
- 元素字块 `<id>-app-element`（内置可选）：白底，两字母代号，下面一条产品色。
- 彩色 X `<id>-icon`（内置可选，也是官网和品牌用的图标）：两壳标志，缩在中间留白。
应用图标都是浅底：深色模式不用黑底，只把白底调暗（app_icon.tile.dark），字和颜色不变。
字母用 glyphs.json 里的轮廓（outline.py 生成），不依赖字体。"""
import json, sys, os

FONT = "-apple-system, 'SF Pro Display', 'Segoe UI', 'PingFang SC', 'Noto Sans SC', system-ui, sans-serif"
LEFT = "M12 14 L29 32 L12 50"
RIGHT = "M52 14 L35 32 L52 50"

def attrs(stroke):
    return f'fill="none" stroke-width="{stroke}" stroke-linecap="round" stroke-linejoin="round"'

def mark(ink, right, stroke=7.0):
    a = attrs(stroke)
    return f'<path d="{LEFT}" stroke="{ink}" {a}/><path d="{RIGHT}" stroke="{right}" {a}/>'

def svg(w, h, body, label):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'role="img" aria-label="{label}">{body}</svg>\n')

def text_width(s, fs, bold):
    w = 0
    for ch in s:
        if ch == " ": w += 0.28
        elif ch.isupper(): w += 0.66 if bold else 0.62
        elif ch in "il": w += 0.26
        else: w += 0.56 if bold else 0.52
    return w * fs

def glyph_run(G, s, cx, base, fs, fill, ls=0.0):
    """把一串字母按轮廓排好，水平居中在 cx，基线在 base。"""
    k = fs / G["unitsPerEm"]
    total = sum(G["glyphs"][ch]["adv"] for ch in s) * k + ls * (len(s) - 1)
    x, parts = cx - total / 2, []
    for ch in s:
        g = G["glyphs"][ch]
        parts.append(f'<path transform="translate({x:.3f} {base}) scale({k:.6f} {-k:.6f})" d="{g["d"]}"/>')
        x += g["adv"] * k + ls
    return f'<g fill="{fill}">' + "".join(parts) + "</g>"

def icon_colors(reg, p, mode):
    """应用图标永远是浅底深字：深色模式只把白底调暗，不换成黑底，字和颜色都用浅色模式的值。"""
    tile = reg["app_icon"]["tile"][mode]
    ink = reg["ink"]["light"]
    col = reg["neutral"]["light"] if p["kind"] == "master" else p["color"]["light"]
    return tile, ink, col

def x_icon(reg, p, mode, small=False):
    """彩色 X 图标：两壳缩到方格中间，四周留白。"""
    tile, ink, col = icon_colors(reg, p, mode)
    a = reg["app_icon"]["mark_scale"]["small" if small else "regular"]
    sw = reg["app_icon"]["mark_stroke"]["small" if small else "regular"]
    return (f'<rect width="64" height="64" fill="{tile}"/>'
            f'<g transform="translate(32 32) scale({a}) translate(-32 -32)">{mark(ink, col, stroke=sw)}</g>')

def app_icons(reg, G, p, mode):
    tile, ink, col = icon_colors(reg, p, mode)
    bg = f'<rect width="64" height="64" fill="{tile}"/>'
    capsule = (bg + f'<rect x="9" y="20" width="46" height="24" rx="12" fill="{ink}"/>'
               + glyph_run(G, p["initial"], 22, 38.6, 17, tile)
               + f'<circle cx="43" cy="32" r="4.2" fill="{col}"/>')
    element = (bg + glyph_run(G, p["symbol"], 32, 39, 24, ink, ls=-0.6)
               + f'<rect x="20" y="46" width="24" height="3.4" rx="1.7" fill="{col}"/>')
    return capsule, element

def build(reg, out):
    os.makedirs(out, exist_ok=True)
    files = {}
    G = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "glyphs.json")))
    for p in reg["products"]:
        for mode in ("light", "dark"):
            ink, paper, sec = reg["ink"][mode], reg["paper"][mode], reg["secondary"][mode]
            right = reg["neutral"][mode] if p["kind"] == "master" else p["color"][mode]
            sfx = "" if mode == "light" else "-dark"
            # 标准标
            files[f'{p["id"]}-mark{sfx}.svg'] = svg(64, 64, mark(ink, right), p["wordmark"])
            # 字标组合：标 + “<名称> Shell”
            fs = 28
            name = "App X" if p["kind"] == "master" else p["name"]
            rest = " Shell"
            tw = text_width(name, fs, True) + text_width(rest, fs, False)
            W = int(64 + 14 + tw + 12)
            body = (f'<g>{mark(ink, right)}</g>'
                    f'<text x="78" y="42" font-family="{FONT}" font-size="{fs}" letter-spacing="-0.3">'
                    f'<tspan font-weight="650" fill="{ink}">{name}</tspan>'
                    f'<tspan font-weight="400" fill="{sec}">{rest}</tspan></text>')
            files[f'{p["id"]}-lockup{sfx}.svg'] = svg(W, 64, body, p["wordmark"])
            # 应用图标：满版方形底，系统自己加圆角或遮罩
            # 彩色 X 图标：白底，两壳缩小留白；深色模式白底调暗
            files[f'{p["id"]}-icon{sfx}.svg'] = svg(64, 64, x_icon(reg, p, mode), p["wordmark"] + " 彩色 X 图标")
            # 小图标（32px 以下）：留白少一些，线条加粗
            files[f'{p["id"]}-icon-small{sfx}.svg'] = svg(64, 64, x_icon(reg, p, mode, small=True), p["wordmark"] + " 小图标")
            # 字母胶囊（默认应用图标）和元素字块（内置可选）：只给各个壳，母品牌只用两壳标志
            if p["kind"] != "master":
                cap, ele = app_icons(reg, G, p, mode)
                files[f'{p["id"]}-app-capsule{sfx}.svg'] = svg(64, 64, cap, p["wordmark"] + " 应用图标")
                files[f'{p["id"]}-app-element{sfx}.svg'] = svg(64, 64, ele, p["wordmark"] + " 应用图标（元素字块）")
    for n, s in files.items():
        with open(os.path.join(out, n), "w") as f:
            f.write(s)
    return sorted(files)

if __name__ == "__main__":
    reg = json.load(open(sys.argv[1]))
    for n in build(reg, sys.argv[2]):
        print(n)
