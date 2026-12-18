#!/usr/bin/env python3
"""把应用图标里用到的字母转成轮廓，写进 glyphs.json，这样 gen.py 不依赖任何字体。
用法：python3 outline.py products.json Inter-Bold.otf glyphs.json
字体：Inter Bold（SIL Open Font License 1.1），只取轮廓，不分发字体文件。
新加一个壳时，在 products.json 里写好 initial 和 symbol，再跑一次本脚本。"""
import json, sys
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen

def main(reg_path, font_path, out_path):
    reg = json.load(open(reg_path))
    chars = sorted({ch for p in reg["products"] for ch in p.get("initial", "") + p.get("symbol", "")})
    font = TTFont(font_path)
    cmap, gs = font.getBestCmap(), font.getGlyphSet()
    glyphs = {}
    for ch in chars:
        name = cmap[ord(ch)]
        pen = SVGPathPen(gs, lambda v: f"{round(v)}")
        gs[name].draw(pen)
        glyphs[ch] = {"adv": gs[name].width, "d": pen.getCommands()}
    out = {"font": "Inter Bold " + font["name"].getDebugName(5).split(";")[0],
           "license": "SIL Open Font License 1.1",
           "unitsPerEm": font["head"].unitsPerEm, "glyphs": glyphs}
    with open(out_path, "w") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
        f.write("\n")
    print(" ".join(chars))

if __name__ == "__main__":
    main(*sys.argv[1:4])
