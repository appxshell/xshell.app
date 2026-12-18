#!/usr/bin/env python3
"""生成 App X Shell 各产品的标志、字标组合和应用图标（SVG）。
用法：python3 gen.py products.json 输出目录
规则见 brand/README.md：左壳不变，右壳换色，图标里两壳之间放产品记号。"""
import json, sys, os

FONT = "-apple-system, 'SF Pro Display', 'Segoe UI', 'PingFang SC', 'Noto Sans SC', system-ui, sans-serif"

def shells(ink, color, stroke=7.0, spread=False):
    # 标准标：两壳相合成 X；图标版：两壳分开，中间留出放记号的位置
    if spread:
        l, r = "M9 17 L22 32 L9 47", "M55 17 L42 32 L55 47"
    else:
        l, r = "M12 14 L29 32 L12 50", "M52 14 L35 32 L52 50"
    a = f'fill="none" stroke-width="{stroke}" stroke-linecap="round" stroke-linejoin="round"'
    return f'<path d="{l}" stroke="{ink}" {a}/><path d="{r}" stroke="{color}" {a}/>'

def glyph(kind, color):
    if kind == "dot":
        return f'<circle cx="32" cy="32" r="5.4" fill="{color}"/>'
    if kind == "link":
        return (f'<path d="M32 25 V39" stroke="{color}" stroke-width="2.4" stroke-linecap="round"/>'
                f'<circle cx="32" cy="24.5" r="3.2" fill="{color}"/><circle cx="32" cy="39.5" r="3.2" fill="{color}"/>')
    if kind == "window":
        return f'<rect x="26.5" y="26.5" width="11" height="11" rx="2.6" fill="none" stroke="{color}" stroke-width="2.6"/>'
    if kind == "lines":
        return "".join(f'<path d="M27 {y} H37" stroke="{color}" stroke-width="2.6" stroke-linecap="round"/>' for y in (27, 32, 37))
    return ""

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

def build(reg, out):
    os.makedirs(out, exist_ok=True)
    files = {}
    for p in reg["products"]:
        for mode in ("light", "dark"):
            ink, paper, sec = reg["ink"][mode], reg["paper"][mode], reg["secondary"][mode]
            c = p["color"][mode]
            sfx = "" if mode == "light" else "-dark"
            # 标准标（无记号）
            files[f'{p["id"]}-mark{sfx}.svg'] = svg(64, 64, shells(ink, c), p["wordmark"])
            # 字标组合：标 + “<名称> Shell”
            fs = 28
            if p["kind"] == "master":
                name, rest = "App X", " Shell"
            else:
                name, rest = p["name"], " Shell"
            tw = text_width(name, fs, True) + text_width(rest, fs, False)
            W = int(64 + 14 + tw + 12)
            body = (f'<g>{shells(ink, c)}</g>'
                    f'<text x="78" y="42" font-family="{FONT}" font-size="{fs}" letter-spacing="-0.3">'
                    f'<tspan font-weight="650" fill="{ink}">{name}</tspan>'
                    f'<tspan font-weight="400" fill="{sec}">{rest}</tspan></text>')
            files[f'{p["id"]}-lockup{sfx}.svg'] = svg(W, 64, body, p["wordmark"])
            # 应用图标：满版方形底，系统自己加圆角或遮罩
            if p["kind"] == "master":
                inner = shells(ink, c, stroke=6.5)
            else:
                inner = shells(ink, c, stroke=6, spread=True) + glyph(p["glyph"], c)
            files[f'{p["id"]}-icon{sfx}.svg'] = svg(64, 64, f'<rect width="64" height="64" fill="{paper}"/>{inner}', p["wordmark"] + " 应用图标")
            # 小尺寸图标（32px 以下）：去掉记号，线条加粗
            files[f'{p["id"]}-icon-small{sfx}.svg'] = svg(64, 64, f'<rect width="64" height="64" fill="{paper}"/>' + shells(ink, c, stroke=7.5), p["wordmark"] + " 小图标")
    for n, s in files.items():
        with open(os.path.join(out, n), "w") as f:
            f.write(s)
    return sorted(files)

if __name__ == "__main__":
    reg = json.load(open(sys.argv[1]))
    for n in build(reg, sys.argv[2]):
        print(n)
