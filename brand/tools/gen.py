#!/usr/bin/env python3
"""生成 App X Shell 各产品的标志、字标组合和应用图标（SVG）。
用法：python3 gen.py products.json 输出目录
规则见 brand/README.md：
- 左壳永远是墨色（ink）。
- 母品牌右壳用中性灰，整体只有黑白灰。
- 每个壳有一对颜色：右壳上半条线用上色，下半条线用下色（双色）；
  应用图标等大尺寸场合，右壳用从上色到下色的渐变。
- 标志中间不放任何符号。"""
import json, sys, os

FONT = "-apple-system, 'SF Pro Display', 'Segoe UI', 'PingFang SC', 'Noto Sans SC', system-ui, sans-serif"
LEFT = "M12 14 L29 32 L12 50"
RIGHT = "M52 14 L35 32 L52 50"
RIGHT_TOP = "M52 14 L35 32"
RIGHT_BOTTOM = "M35 32 L52 50"

def attrs(stroke):
    return f'fill="none" stroke-width="{stroke}" stroke-linecap="round" stroke-linejoin="round"'

def mark(ink, right, stroke=7.0, style="split", gid="g"):
    """right：母品牌是一个颜色字符串；壳是 {"top","bottom"}。
    style：split 双色（上下两条线各一色）；gradient 渐变（从上色到下色）。"""
    a = attrs(stroke)
    defs = ""
    out = f'<path d="{LEFT}" stroke="{ink}" {a}/>'
    if isinstance(right, str):
        out += f'<path d="{RIGHT}" stroke="{right}" {a}/>'
    elif style == "gradient":
        defs = (f'<defs><linearGradient id="{gid}" gradientUnits="userSpaceOnUse" x1="0" y1="14" x2="0" y2="50">'
                f'<stop offset="0" stop-color="{right["top"]}"/><stop offset="1" stop-color="{right["bottom"]}"/>'
                f'</linearGradient></defs>')
        out += f'<path d="{RIGHT}" stroke="url(#{gid})" {a}/>'
    else:
        out += (f'<path d="{RIGHT_TOP}" stroke="{right["top"]}" {a}/>'
                f'<path d="{RIGHT_BOTTOM}" stroke="{right["bottom"]}" {a}/>')
    return defs + out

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
            right = reg["neutral"][mode] if p["kind"] == "master" else p["color"][mode]
            sfx = "" if mode == "light" else "-dark"
            gid = f'xs-{p["id"]}-{mode}'
            # 标准标：双色
            files[f'{p["id"]}-mark{sfx}.svg'] = svg(64, 64, mark(ink, right), p["wordmark"])
            # 渐变标：大尺寸展示用（母品牌没有渐变版）
            if p["kind"] != "master":
                files[f'{p["id"]}-mark-gradient{sfx}.svg'] = svg(64, 64, mark(ink, right, style="gradient", gid=gid + "-m"), p["wordmark"])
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
            # 应用图标：满版方形底，系统自己加圆角或遮罩；壳用渐变
            bg = f'<rect width="64" height="64" fill="{paper}"/>'
            files[f'{p["id"]}-icon{sfx}.svg'] = svg(64, 64, bg + mark(ink, right, stroke=6.5, style="gradient", gid=gid + "-i"), p["wordmark"] + " 应用图标")
            # 小图标（32px 以下）：双色，线条加粗
            files[f'{p["id"]}-icon-small{sfx}.svg'] = svg(64, 64, bg + mark(ink, right, stroke=7.5), p["wordmark"] + " 小图标")
    for n, s in files.items():
        with open(os.path.join(out, n), "w") as f:
            f.write(s)
    return sorted(files)

if __name__ == "__main__":
    reg = json.load(open(sys.argv[1]))
    for n in build(reg, sys.argv[2]):
        print(n)
