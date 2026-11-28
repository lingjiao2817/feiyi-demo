# -*- coding: utf-8 -*-
"""
非遗数承 · 教学示意图生成器
--------------------------------------------------
生成 640×420 横版示意图，替代原先 253×354 的空白占位图。

每张图不再是「一块底色 + 两行字」，而是带动作要素的真实示意：
  · 槌身（水平双头棒）
  · 双手握点
  · 手腕轴心 + 旋转弧箭头
  · 水平参考虚线 / 复位弧线
  · 步骤序号与要点标注

使用者拿到真人素材后，直接覆盖 assets/ 下同名文件即可，页面无需改动。
"""
from PIL import Image, ImageDraw, ImageFont
import os

W, H = 640, 420
BG = (253, 248, 242)        # 暖米底
GRID = (240, 228, 214)      # 网格线
RED = (200, 16, 46)         # 非遗红
RED_SOFT = (253, 236, 239)
INK = (60, 50, 46)
INK2 = (140, 126, 118)

FONT_CANDIDATES = [
    "C:/Windows/Fonts/msyh.ttc",
    "C:/Windows/Fonts/msyhbd.ttc",
    "C:/Windows/Fonts/simhei.ttf",
]


def load_font(size, bold=False):
    for path in FONT_CANDIDATES:
        if os.path.exists(path):
            try:
                if path.endswith(".ttc"):
                    idx = 1 if (bold and "bd" not in path) else 0
                    return ImageFont.truetype(path, size, index=idx)
                return ImageFont.truetype(path, size)
            except Exception:
                continue
    return ImageFont.load_default()


def base_canvas():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    # 底纹网格
    for x in range(0, W, 40):
        d.line([(x, 0), (x, H)], fill=GRID, width=1)
    for y in range(0, H, 40):
        d.line([(0, y), (W, y)], fill=GRID, width=1)
    # 外框
    d.rectangle([6, 6, W - 7, H - 7], outline=(232, 216, 198), width=2)
    return img, d


def draw_badge(d, num):
    """左上角圆形序号徽章"""
    cx, cy, r = 46, 46, 26
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=RED)
    f = load_font(26, bold=True)
    d.text((cx, cy + 1), str(num), fill=(255, 255, 255), anchor="mm", font=f)


def draw_stick(d, cy, half=150, thick=13):
    """水平槌身：双头棒"""
    x0, x1 = W // 2 - half, W // 2 + half
    d.rounded_rectangle([x0, cy - thick // 2, x1, cy + thick // 2],
                        radius=thick // 2, fill=(120, 78, 52))
    # 槌头加深
    for x in (x0, x1 - 26):
        d.rounded_rectangle([x, cy - thick // 2 - 2, x + 26, cy + thick // 2 + 2],
                            radius=8, fill=(92, 58, 38))
    return x0, x1


def draw_grips(d, cy, positions, active=False):
    """双手握点"""
    for px in positions:
        d.ellipse([px - 17, cy - 17, px + 17, cy + 17],
                  fill=RED if active else (255, 255, 255),
                  outline=RED, width=3)


def draw_axis(d, cy, cx):
    """手腕轴心"""
    d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=RED)
    d.ellipse([cx - 15, cy - 15, cx + 15, cy + 15], outline=RED, width=2)


def draw_arc_arrow(d, cy, cx, radius, start, end, label=None):
    """旋转弧箭头"""
    d.arc([cx - radius, cy - radius, cx + radius, cy + radius],
          start=start, end=end, fill=RED, width=4)
    # 箭头端点
    import math
    rad = math.radians(end)
    ax = cx + radius * math.cos(rad)
    ay = cy + radius * math.sin(rad)
    d.ellipse([ax - 5, ay - 5, ax + 5, ay + 5], fill=RED)
    if label:
        f = load_font(16, bold=True)
        d.text((cx, cy - radius - 16), label, fill=RED, anchor="mm", font=f)


def draw_ref_line(d, cy, x0, x1, text):
    """水平参考虚线 + 标注"""
    for x in range(x0, x1, 12):
        d.line([(x, cy), (x + 6, cy)], fill=(176, 162, 150), width=2)
    f = load_font(15)
    d.text((x1 + 6, cy), text, fill=INK2, anchor="lm", font=f)


def draw_caption(d, title, desc, note=None):
    """底部标题条"""
    f1 = load_font(25, bold=True)
    f2 = load_font(16)
    y = H - 92
    d.rectangle([0, y - 14, W, H], fill=(255, 255, 255))
    d.line([(0, y - 14), (W, y - 14)], fill=RED, width=3)
    d.text((W // 2, y + 16), title, fill=INK, anchor="mm", font=f1)
    d.text((W // 2, y + 48), desc, fill=INK2, anchor="mm", font=f2)
    if note:
        f3 = load_font(14)
        tw = d.textlength(note, font=f3)
        d.rounded_rectangle([W - 24 - tw - 18, 20, W - 24, 48],
                            radius=14, fill=RED_SOFT)
        d.text((W - 24 - 9 - tw / 2, 34), note, fill=RED, anchor="mm", font=f3)


def draw_footnote(d, text):
    f = load_font(13)
    d.text((W // 2, H - 14), text, fill=(196, 184, 172), anchor="mm", font=f)


# ── 第1步：预备握槌 ──────────────────────────────
def make_step1():
    img, d = base_canvas()
    cy = 190
    draw_badge(d, 1)
    draw_stick(d, cy)
    draw_grips(d, cy, [W // 2 - 72, W // 2 + 72], active=True)
    f = load_font(15)
    d.text((W // 2 - 72, cy - 40), "左手", fill=RED, anchor="mm", font=f)
    d.text((W // 2 + 72, cy - 40), "右手", fill=RED, anchor="mm", font=f)
    d.text((W // 2, cy + 52), "槌身中部", fill=INK2, anchor="mm", font=f)
    draw_caption(d, "第1步 · 预备握槌", "双脚与肩同宽，膝盖微屈，双手握槌中部", "掐而不紧")
    draw_footnote(d, "示意图 · 待替换为真人素材")
    return img


# ── 第2步：内旋启动 ──────────────────────────────
def make_step2():
    img, d = base_canvas()
    cy = 190
    draw_badge(d, 2)
    draw_stick(d, cy)
    draw_grips(d, cy, [W // 2 - 72, W // 2 + 72], active=True)
    draw_axis(d, cy, W // 2 - 72)
    draw_arc_arrow(d, cy, W // 2 - 72, 78, 200, 340, "内旋")
    f = load_font(15)
    d.text((W // 2 + 96, cy - 44), "手臂固定", fill=INK2, anchor="mm", font=f)
    d.line([(W // 2 + 72, cy), (W // 2 + 72, cy - 70)], fill=(176, 162, 150), width=2)
    draw_caption(d, "第2步 · 内旋启动", "手腕为轴发力，手臂固定，带动棒身旋转", "手腕为轴")
    draw_footnote(d, "示意图 · 待替换为真人素材")
    return img


# ── 第3步：水平控槌 ──────────────────────────────
def make_step3():
    img, d = base_canvas()
    cy = 190
    draw_badge(d, 3)
    draw_stick(d, cy)
    draw_grips(d, cy, [W // 2 - 72, W // 2 + 72], active=True)
    draw_ref_line(d, cy, 120, W // 2 - 130, "水平基准")
    draw_ref_line(d, cy, W // 2 + 130, W - 150, "")
    f = load_font(14)
    d.text((W // 2, cy - 52), "两端对齐", fill=RED, anchor="mm", font=f)
    d.text((W // 2, cy + 54), "棒身与地面平行", fill=INK2, anchor="mm", font=f)
    draw_caption(d, "第3步 · 水平控槌", "棒身转至水平，双手微抬，两端对齐", "核心动作")
    draw_footnote(d, "示意图 · 待替换为真人素材")
    return img


# ── 第4步：还原定型 ──────────────────────────────
def make_step4():
    img, d = base_canvas()
    cy = 190
    draw_badge(d, 4)
    draw_stick(d, cy)
    draw_grips(d, cy, [W // 2 - 72, W // 2 + 72], active=True)
    draw_axis(d, cy, W // 2 - 72)
    draw_arc_arrow(d, cy, W // 2 - 72, 78, 340, 200, "复位")
    f = load_font(15)
    d.text((W // 2, cy + 52), "回到胸前 · 姿态端正", fill=INK2, anchor="mm", font=f)
    draw_caption(d, "第4步 · 还原定型", "手腕平稳复位，棒身回到胸前", "平稳复位")
    draw_footnote(d, "示意图 · 待替换为真人素材")
    return img


# ── 标准动作图（陪练对照）────────────────────────
def make_standard():
    img, d = base_canvas()
    cy = 180
    draw_stick(d, cy, half=160)
    draw_grips(d, cy, [W // 2 - 76, W // 2 + 76], active=True)
    draw_ref_line(d, cy, 100, W // 2 - 140, "水平")
    draw_ref_line(d, cy, W // 2 + 140, W - 140, "")

    f = load_font(15, bold=True)
    fs = load_font(14)
    # 三个观察点标注
    marks = [
        (W // 2 - 76, cy - 58, "① 握槌位置"),
        (W // 2 + 76, cy - 58, "② 棒身水平"),
        (W // 2, cy + 62, "③ 手肘内收"),
    ]
    for mx, my, label in marks:
        d.line([(mx, cy), (mx, my)], fill=RED, width=2)
        d.ellipse([mx - 4, my - 4, mx + 4, my + 4], fill=RED)
        tw = d.textlength(label, font=fs)
        d.rounded_rectangle([mx - tw / 2 - 10, my - 30, mx + tw / 2 + 10, my - 6],
                            radius=10, fill=RED_SOFT)
        d.text((mx, my - 18), label, fill=RED, anchor="mm", font=fs)

    # 顶部标签
    d.rounded_rectangle([24, 20, 150, 50], radius=15, fill=RED)
    d.text((87, 35), "标准动作", fill=(255, 255, 255), anchor="mm", font=f)
    draw_caption(d, "水平控槌 · 标准姿态", "对照要点：握槌位置 / 棒身水平 / 手肘内收")
    draw_footnote(d, "示意图 · 待替换为真人素材")
    return img


def main():
    os.makedirs("assets", exist_ok=True)
    jobs = {
        "assets/step1.png": make_step1,
        "assets/step2.png": make_step2,
        "assets/step3.png": make_step3,
        "assets/step4.png": make_step4,
        "assets/standard.png": make_standard,
    }
    for path, fn in jobs.items():
        fn().save(path)
        print(f"已生成: {path}  ({W}x{H})")
    print("\n全部完成。拿到真人素材后直接覆盖同名文件即可，页面无需改动。")


if __name__ == "__main__":
    main()
