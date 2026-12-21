"""生成 GitHub 仓库的 Social preview 图（1280×640 PNG）。

用法：python3 brand/tools/social.py brand/products.json brand/assets/social [产品 id ...]
不写产品 id 时只生成母品牌 xshell。需要 Pillow 和 Inter 字体（Inter-Bold.otf、Inter-Regular.otf）。
标志的几何和颜色与 gen.py 生成的 <id>-lockup.svg 相同：左壳 ink，右壳是产品色（母品牌用 neutral）。
"""
import json
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W, H = 1280, 640
SS = 3  # 先按 3 倍画，再缩小，边缘更平滑
FONT_DIRS = [Path('/usr/share/fonts/opentype/inter'), Path.home() / '.fonts', Path('/Library/Fonts')]

# 每个产品一句话，英文，跟官网英文版一致。
TAGLINES = {
    'xshell': 'Native, easy-to-use shells for the apps you use.',
    'dsh': 'A native client for DeepSeek Harness on every device.',
    'link': 'Direct device-to-device connections, built into every app.',
    'browser': 'A cross-platform browser shell.',
    'notes': 'Notes that work the same everywhere.',
    'ui': 'Interface components and the app template for App X Shell.',
    'skills': 'The conventions and agent skills of every App X Shell repository.',
}
# 平台层（ui.xshell、link.xshell）不是壳：用母品牌的标志加文字名，没有产品色，也不带 “Shell”。
EXTRA = {
    'ui': {'id': 'ui', 'kind': 'master', 'name': 'ui.xshell', 'suffix': '', 'domain': 'xshell.app'},
    'link': {'id': 'link', 'kind': 'master', 'name': 'link.xshell', 'suffix': '', 'domain': 'link.xshell.app'},
    # appxshell/skills 是组织的规范仓库，也不是壳：同样用母品牌标志。
    'skills': {'id': 'skills', 'kind': 'master', 'name': 'appxshell/skills', 'suffix': '', 'domain': 'github.com/appxshell/skills'},
}
FOOTNOTE = {'dsh': 'Built on DeepSeek Harness. Not an official DeepSeek product.'}


def font(name, size):
    for d in FONT_DIRS:
        p = d / name
        if p.exists():
            return ImageFont.truetype(str(p), size * SS)
    sys.exit(f'找不到字体 {name}')


def polyline(draw, pts, color, width):
    """圆头圆角的折线，对应 SVG 的 stroke-linecap/linejoin=round。"""
    draw.line(pts, fill=color, width=width)
    r = width / 2
    for x, y in pts:
        draw.ellipse((x - r, y - r, x + r, y + r), fill=color)


def make(reg, pid, out):
    prod = EXTRA.get(pid) or next(p for p in reg['products'] if p['id'] == pid)
    paper, ink, muted = reg['paper']['light'], reg['ink']['light'], reg['secondary']['light']
    right = reg['neutral']['light'] if prod['kind'] == 'master' else prod['color']['light']

    img = Image.new('RGB', (W * SS, H * SS), paper)
    d = ImageDraw.Draw(img)

    # 字标组合：64 单位高的标志 + 28 单位的字，和 lockup.svg 同比例放大。
    s = 3.2 * SS
    bold, regular = font('Inter-Bold.otf', 28 * 3.2), font('Inter-Regular.otf', 28 * 3.2)
    name, shell = prod['name'], prod.get('suffix', ' Shell')
    w_name = d.textlength(name, font=bold)
    w_shell = d.textlength(shell, font=regular)
    total = 78 * s + w_name + w_shell - 12 * s  # 标志左侧留白 12 单位不计入居中
    x0 = (W * SS - total) / 2 - 12 * s
    y0 = 128 * SS
    sw = round(7 * s)
    polyline(d, [(x0 + 12 * s, y0 + 14 * s), (x0 + 29 * s, y0 + 32 * s), (x0 + 12 * s, y0 + 50 * s)], ink, sw)
    polyline(d, [(x0 + 52 * s, y0 + 14 * s), (x0 + 35 * s, y0 + 32 * s), (x0 + 52 * s, y0 + 50 * s)], right, sw)
    base = y0 + 42 * s
    d.text((x0 + 78 * s, base), name, font=bold, fill=ink, anchor='ls')
    d.text((x0 + 78 * s + w_name, base), shell, font=regular, fill=muted, anchor='ls')

    # 一句话和域名。
    d.text((W * SS / 2, 430 * SS), TAGLINES.get(pid, ''), font=font('Inter-Regular.otf', 36), fill=muted, anchor='ms')
    d.text((W * SS / 2, 500 * SS), prod['domain'], font=font('Inter-Medium.otf', 26), fill=reg['neutral']['light'], anchor='ms')
    if pid in FOOTNOTE:
        d.text((W * SS / 2, 590 * SS), FOOTNOTE[pid], font=font('Inter-Regular.otf', 18), fill=reg['neutral']['light'], anchor='ms')

    img.resize((W, H), Image.LANCZOS).save(out / f'{pid}-social.png', optimize=True)
    print(out / f'{pid}-social.png')


if __name__ == '__main__':
    reg = json.loads(Path(sys.argv[1]).read_text())
    out = Path(sys.argv[2])
    out.mkdir(parents=True, exist_ok=True)
    for pid in sys.argv[3:] or ['xshell']:
        make(reg, pid, out)
