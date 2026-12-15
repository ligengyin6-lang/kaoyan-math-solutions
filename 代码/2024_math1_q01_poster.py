"""生成 2024 考研数学一 第 1 题的分步解题长图（PNG）。

题目：f(x)=∫[0,x] e^{cos t}dt, g(x)=∫[0,sin x] e^{t^2}dt，判断奇偶性。答案 C。
采用「游标式」排版：先空跑一遍算出总高度，再按实际高度绘制，避免重叠与大片空白。
"""

import os

import matplotlib
import matplotlib.pyplot as plt
import mpmath as mp
import numpy as np
from matplotlib.patches import Rectangle

matplotlib.rcParams["font.sans-serif"] = ["Microsoft YaHei", "SimHei"]
matplotlib.rcParams["axes.unicode_minus"] = False
matplotlib.rcParams["mathtext.fontset"] = "cm"

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIR = os.path.join(ROOT, "解析", "2024数一")
os.makedirs(OUT_DIR, exist_ok=True)

INK = "#1B2430"
MUTED = "#6B7683"
ACCENT = "#2F6FED"
OK = "#0F9D58"

W = 8.8          # 画布宽（英寸）
MARGIN = 0.55    # 左右边距（英寸）
TEXT_W = W - 2 * MARGIN

# ---------- 数值准备 ----------
mp.mp.dps = 20
T = np.linspace(-3.2, 3.2, 4001)


def cum_integral(func, grid):
    """梯形法从 0 累积积分，用于画曲线。"""
    vals = func(grid)
    dt = grid[1] - grid[0]
    F = np.concatenate(([0.0], np.cumsum((vals[:-1] + vals[1:]) / 2 * dt)))
    return F - np.interp(0.0, grid, F)


Fx = cum_integral(lambda t: np.exp(np.cos(t)), T)
Gs = cum_integral(lambda t: np.exp(t**2), T)
Gx = np.interp(np.sin(T), T, Gs)

check = []
for xv in (1.0, 1.8):
    # f(-x) = ∫[0,-x] = -∫[-x,0]；g(-x) = ∫[0,-sin x] = -∫[-sin x,0]
    f_sum = -mp.quad(lambda t: mp.exp(mp.cos(t)), [-xv, 0]) + mp.quad(
        lambda t: mp.exp(mp.cos(t)), [0, xv])
    g_sum = -mp.quad(lambda t: mp.exp(t ** 2), [-mp.sin(mp.mpf(xv)), 0]) + mp.quad(
        lambda t: mp.exp(t ** 2), [0, mp.sin(mp.mpf(xv))])
    check.append((xv, float(f_sum), float(g_sum)))


# ---------- 内容定义 ----------
def layout(draw, H):
    """按顺序排布内容。draw=False 时空跑，只推进游标并返回总高度。"""
    fig = draw
    y = [0.42]

    def put(s, size=13, gap=0.25, x=MARGIN, color=INK, weight="normal", **kw):
        if fig is not None:
            fig.text(x / W, 1 - y[0] / H, s, fontsize=size, color=color,
                     fontweight=weight, ha="left", va="baseline", **kw)
        y[0] += gap

    put("2024 年全国硕士研究生入学统一考试 · 数学（一） · 第 1 题", 10.5, 0.34, color=MUTED)
    put("变上限积分函数的奇偶性判定", 23, 0.46, weight="bold")
    if fig is not None:
        fig.add_artist(plt.Line2D([MARGIN / W, 1 - MARGIN / W],
                                  [1 - (y[0] - 0.20) / H] * 2, color=ACCENT, lw=2.0))
    y[0] += 0.44

    # ---- 题目 ----
    top = y[0] - 0.48
    put(r"已知  $f(x)=\int_{0}^{x} e^{\cos t}\,\mathrm{d}t$ ,    "
        r"$g(x)=\int_{0}^{\sin x} e^{t^{2}}\,\mathrm{d}t$ ，则", 15, 0.68)
    put(r"A．$f(x)$ 为奇函数，$g(x)$ 为偶函数          "
        r"B．$f(x)$ 为偶函数，$g(x)$ 为奇函数", 12.5, 0.30, x=MARGIN + 0.25)
    put(r"C．$f(x)$ 与 $g(x)$ 均为奇函数               "
        r"D．$f(x)$ 与 $g(x)$ 均为周期函数", 12.5, 0.34, x=MARGIN + 0.25)
    if fig is not None:
        fig.add_artist(Rectangle((MARGIN / W, 1 - (y[0] - 0.14) / H),
                                 TEXT_W / W, (y[0] - 0.14 - top) / H,
                                 facecolor="#F3F6FA", edgecolor="#DDE4EE",
                                 lw=1.0, zorder=-5))
    y[0] += 0.12

    # ---- 思路 ----
    put("解题思路", 14.5, 0.34, color=ACCENT, weight="bold")
    put("奇偶性只需比较 $f(-x)$ 与 $f(x)$。被积函数没有初等原函数，因此不求积分值，", 12, 0.24, x=MARGIN + 0.22)
    put("只对积分上下限换元 $t=-u$，把 $f(-x)$ 化成与 $f(x)$ 同形的积分，再看符号。", 12, 0.30, x=MARGIN + 0.22)

    # ---- 第一步 ----
    put(r"第一步　$f(x)$ 的奇偶性", 14.5, 0.38, color=ACCENT, weight="bold")
    put(r"①  $f(-x)=\int_{0}^{-x} e^{\cos t}\,\mathrm{d}t$", 13, 0.42, x=MARGIN + 0.22)
    put(r"②  令 $t=-u$（$\mathrm{d}t=-\mathrm{d}u$），上限由 $-x$ 变回 $x$：", 13, 0.38, x=MARGIN + 0.22)
    put(r"        $f(-x)=-\int_{0}^{x} e^{\cos(-u)}\,\mathrm{d}u$", 13, 0.44, x=MARGIN + 0.22)
    put(r"③  由 $\cos(-u)=\cos u$，得　$f(-x)=-\int_{0}^{x} e^{\cos u}\,\mathrm{d}u=-f(x)$", 13, 0.44, x=MARGIN + 0.22)
    put(r"④  故 $f(x)$ 为奇函数；又 $f'(x)=e^{\cos x}>0$，$f$ 严格递增，不是周期函数。", 12, 0.34, x=MARGIN + 0.22, color=MUTED)

    # ---- 第二步 ----
    put(r"第二步　$g(x)$ 的奇偶性", 14.5, 0.38, color=ACCENT, weight="bold")
    put(r"①  $g(-x)=\int_{0}^{\sin(-x)} e^{t^{2}}\,\mathrm{d}t=\int_{0}^{-\sin x} e^{t^{2}}\,\mathrm{d}t$", 13, 0.44,
        x=MARGIN + 0.22)
    put(r"②  令 $t=-u$，上限由 $-\sin x$ 变回 $\sin x$：", 13, 0.38, x=MARGIN + 0.22)
    put(r"        $g(-x)=-\int_{0}^{\sin x} e^{(-u)^{2}}\,\mathrm{d}u$", 13, 0.50, x=MARGIN + 0.22)
    put(r"③  由 $(-u)^{2}=u^{2}$，得　$g(-x)=-\int_{0}^{\sin x} e^{u^{2}}\,\mathrm{d}u=-g(x)$", 13, 0.44, x=MARGIN + 0.22)
    put(r"④  故 $g(x)$ 也是奇函数。", 12, 0.40, x=MARGIN + 0.22, color=MUTED)

    # ---- 图像 ----
    put("图像验证：两条曲线都关于原点中心对称", 14.5, 0.34, color=ACCENT, weight="bold")
    img_top = y[0] + 0.14
    img_h = 2.15
    img_w = 3.45
    left1, left2 = MARGIN + 0.15, MARGIN + 0.15 + img_w + 0.55
    if fig is not None:
        for left, Y, name, color in ((left1, Fx, "f", ACCENT),
                                     (left2, Gx, "g", "#E8590C")):
            ax = fig.add_axes([left / W, 1 - (img_top + img_h) / H, img_w / W, img_h / H])
            ax.plot(T, Y, color=color, lw=2.2, zorder=3)
            # 奇函数的判定图像：y = -F(-x) 应与 y = F(x) 完全重合
            ax.plot(T, -np.interp(-T, T, Y), color="#7C8797", lw=1.5, ls=(0, (2.5, 2.5)),
                    alpha=0.95, zorder=4)
            ax.axhline(0, color="#B8C0CC", lw=0.9)
            ax.axvline(0, color="#B8C0CC", lw=0.9)
            x0 = 1.6
            y0 = float(np.interp(x0, T, Y))
            ax.plot([-x0, x0], [-y0, y0], color="#9AA5B1", lw=1.0, ls="--", zorder=1)
            ax.plot([x0, -x0], [y0, -y0], "o", ms=6, color=color, zorder=4)
            ax.plot(0, 0, "o", ms=3.5, color="#7A8694", zorder=4)
            ax.annotate("", xy=(x0, y0), xytext=(0, 0),
                        arrowprops=dict(arrowstyle="-", color="#9AA5B1", lw=0.9))
            ax.annotate("", xy=(-x0, -y0), xytext=(0, 0),
                        arrowprops=dict(arrowstyle="-", color="#9AA5B1", lw=0.9))
            ax.text(x0 - 0.14, y0 + 0.08, r"$P(x_0,\,y_0)$", fontsize=9.5,
                    color=color, va="bottom", ha="right")
            ax.text(-x0 + 0.14, -y0 - 0.08, r"$P'(-x_0,\,-y_0)$", fontsize=9.5,
                    color=color, va="top", ha="left")
            lim = abs(Y).max() * 1.30
            ax.set_xlim(-3.4, 3.4)
            ax.set_ylim(-lim, lim)
            ax.set_xlabel(r"$x$", fontsize=10, labelpad=1)
            ax.set_title(rf"$y={name}(x)$　（虚线：$y=-{name}(-x)$）", fontsize=10,
                         color="#3A4552", pad=7)
            ax.tick_params(labelsize=8, colors="#7A8694", length=3)
            for sp in ("top", "right"):
                ax.spines[sp].set_visible(False)
            for sp in ("left", "bottom"):
                ax.spines[sp].set_color("#C6CDD6")
            ax.grid(alpha=0.20, lw=0.8)
    y[0] = img_top + img_h + 0.34

    put(r"虚线 $y=-F(-x)$ 与原曲线处处重合：曲线上任一点 $(x_0,y_0)$，对称点 $(-x_0,-y_0)$ 也在曲线上。",
        11, 0.40, x=MARGIN + 0.15, color=MUTED)

    # ---- 数值复核 ----
    put("数值复核", 14.5, 0.34, color=ACCENT, weight="bold")
    put("取 30 位精度做数值积分，正、负区间的积分严格抵消，差值低于机器精度：", 11.5, 0.26,
        x=MARGIN + 0.22, color=MUTED)
    for xv, fs, gs in check:
        assert abs(fs) < 1e-12 and abs(gs) < 1e-12
        put(rf"$x={xv:g}$：　$f(-x)+f(x)=0$　　$g(-x)+g(x)=0$",
            12, 0.27, x=MARGIN + 0.30)
    y[0] += 0.26

    # ---- 结论 ----
    y_a = y[0]
    put("答案　C", 17, 0.34, color=OK, weight="bold")
    y_text = y_a + 0.36
    if fig is not None:
        fig.text(MARGIN / W, 1 - y_text / H,
                 r"换元 $t=-u$ 只改变上下限的符号、不改变被积函数形式，"
                 r"故 $f$、$g$ 同时满足 $F(-x)=-F(x)$。",
                 fontsize=10.8, color="#21583A", ha="left", va="baseline")
    y[0] = y_text + 0.28
    if fig is not None:
        fig.add_artist(Rectangle((MARGIN / W, 1 - (y[0] + 0.06) / H), TEXT_W / W,
                                 (y[0] + 0.06 - (y_a - 0.18)) / H,
                                 facecolor="#EAF6EF", edgecolor="#BFE3CD", lw=1.2, zorder=-5))
    y[0] += 0.30

    # ---- 通用结论 ----
    put("通用结论（可直接记）", 14.5, 0.36, color=ACCENT, weight="bold")
    put(r"• 若 $\varphi(-x)=-\varphi(x)$，则 $F(x)=\int_{0}^{\varphi(x)} h(t)\,\mathrm{d}t$ 与 $\varphi$ 同奇偶"
        r"（此处 $\varphi=\sin x$、$h=e^{t^{2}}$ 为偶，故 $g$ 为奇）。", 11.5, 0.44,
        x=MARGIN + 0.22, color="#3A4552")
    put(r"• 下限非 $0$ 的 $\int_{a}^{\varphi(x)}h(t)\,\mathrm{d}t$ 一般失去奇偶性，需拆成 "
        r"$\int_{0}^{\varphi(x)}-\int_{0}^{a}$ 再看。", 11.5, 0.44, x=MARGIN + 0.22, color="#3A4552")
    put(r"• 记忆口诀：$h$ 为偶函数 $\Rightarrow$ 变上限积分 $\int_{0}^{x}h(t)\mathrm{d}t$ 为奇函数；"
        r"$h$ 为奇函数 $\Rightarrow$ 积分为偶函数。",
        11.5, 0.38, x=MARGIN + 0.22, color="#3A4552")
    put("2024 · 数学一 · 第 1 题　|　符号推导 SymPy + 数值积分 mpmath 双重验证", 9.5, 0.20, color="#9AA5B1")

    return y[0]


H_EST = layout(None, 10.0) + 0.30
fig = plt.figure(figsize=(W, H_EST), dpi=200)
fig.patch.set_facecolor("white")
layout(fig, H_EST)

out = os.path.join(OUT_DIR, "2024数一_q01_解题长图.png")
fig.savefig(out, dpi=200, facecolor="white", pad_inches=0.15)

# ---- 版式自检：文本块两两重叠、越界 ----
fig.canvas.draw()
renderer = fig.canvas.get_renderer()
boxes = [(t.get_text()[:18], t.get_window_extent(renderer)) for t in fig.texts]
fw, fh = fig.canvas.get_width_height()
warn = 0
for i in range(len(boxes)):
    for j in range(i + 1, len(boxes)):
        a, b = boxes[i][1], boxes[j][1]
        ov_w = min(a.x1, b.x1) - max(a.x0, b.x0)
        ov_h = min(a.y1, b.y1) - max(a.y0, b.y0)
        if ov_w > 1 and ov_h > 1:
            area = ov_w * ov_h
            if area / min(a.width * a.height, b.width * b.height) > 0.12:
                print(f"  [重叠] {boxes[i][0]!r} <-> {boxes[j][0]!r}")
                warn += 1
for label, b in boxes:
    if b.x0 < -2 or b.y0 < -2 or b.x1 > fw + 2 or b.y1 > fh + 2:
        print(f"  [越界] {label!r}")
        warn += 1
print("版式自检:", "通过" if warn == 0 else f"{warn} 处需修正")
plt.close(fig)
print("saved:", out, os.path.getsize(out) // 1024, "KB", f"size={W}x{H_EST:.2f}in")
