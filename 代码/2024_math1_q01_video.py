"""生成 2024 考研数学一 第 1 题的讲解动画（MP4）。

时间轴（秒）：
  0 - 6     标题 + 题目
  5.5 - 20  左右两栏并列：f(x)、g(x) 的换元推导逐行出现
  19.5 - 29 图像：两条曲线逐段绘出，一对对称点沿曲线同步移动
  28.5 - 36 结论 C
"""

import os

import matplotlib
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FFMpegWriter, FuncAnimation

matplotlib.rcParams["font.sans-serif"] = ["Microsoft YaHei", "SimHei"]
matplotlib.rcParams["axes.unicode_minus"] = False
matplotlib.rcParams["mathtext.fontset"] = "cm"
matplotlib.rcParams["animation.ffmpeg_path"] = __import__("imageio_ffmpeg").get_ffmpeg_exe()

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIR = os.path.join(ROOT, "解析", "2024数一")
os.makedirs(OUT_DIR, exist_ok=True)

INK = "#1B2430"
MUTED = "#6B7683"
ACCENT = "#2F6FED"
OK = "#0F9D58"

FPS = 30
DURATION = 36.0

# ---------- 数据 ----------
T = np.linspace(-3.2, 3.2, 1601)


def cum_integral(func, grid):
    vals = func(grid)
    dt = grid[1] - grid[0]
    F = np.concatenate(([0.0], np.cumsum((vals[:-1] + vals[1:]) / 2 * dt)))
    return F - np.interp(0.0, grid, F)


Fx = cum_integral(lambda t: np.exp(np.cos(t)), T)
Gs = cum_integral(lambda t: np.exp(t**2), T)
Gx = np.interp(np.sin(T), T, Gs)

fig = plt.figure(figsize=(12.8, 7.2), dpi=100)
fig.patch.set_facecolor("white")


def smooth(t, t0, dur=0.55):
    """在 t0 之后 dur 秒内从 0 平滑过渡到 1。"""
    return float(np.clip((t - t0) / dur, 0, 1))


def window(t, t0, t1, dur=0.55):
    """区间 [t0, t1] 内为 1，两端平滑过渡。"""
    return smooth(t, t0, dur) * (1 - smooth(t, t1, dur))


# ---------- 第一幕：标题与题目 ----------
g_title = []
g_title.append(fig.text(0.5, 0.86, "2024 年全国硕士研究生入学统一考试 · 数学（一）",
                        fontsize=15, color=MUTED, ha="center", va="center"))
g_title.append(fig.text(0.5, 0.79, "第 1 题　变上限积分函数的奇偶性", fontsize=30,
                        color=INK, fontweight="bold", ha="center", va="center"))
g_title.append(fig.text(0.5, 0.66,
                        r"已知  $f(x)=\int_{0}^{x} e^{\cos t}\,\mathrm{d}t$ ，   "
                        r"$g(x)=\int_{0}^{\sin x} e^{t^{2}}\,\mathrm{d}t$ ，则",
                        fontsize=20, color=INK, ha="center", va="center"))
g_title.append(fig.text(0.5, 0.55,
                        r"A．$f$ 奇 $g$ 偶      B．$f$ 偶 $g$ 奇      "
                        r"C．$f$、$g$ 均奇      D．$f$、$g$ 均周期",
                        fontsize=15, color="#3A4552", ha="center", va="center"))

# ---------- 第二幕：两栏推导 ----------
COL_L, COL_R = 0.055, 0.525
g_steps = []


def add_line(t_start, x, y, s, size=14, color=INK, weight="normal"):
    txt = fig.text(x, y, s, fontsize=size, color=color, fontweight=weight,
                   ha="left", va="baseline")
    g_steps.append((t_start, txt))
    return txt


add_line(6.2, COL_L, 0.90, r"第一步　$f(x)$ 的奇偶性", 17, ACCENT, "bold")
add_line(6.9, COL_L + 0.02, 0.80, r"①  $f(-x)=\int_{0}^{-x} e^{\cos t}\,\mathrm{d}t$")
add_line(7.6, COL_L + 0.02, 0.70, r"②  令 $t=-u$（$\mathrm{d}t=-\mathrm{d}u$）", 13.5, "#3A4552")
add_line(8.2, COL_L + 0.06, 0.61, r"$f(-x)=-\int_{0}^{x} e^{\cos(-u)}\,\mathrm{d}u$")
add_line(9.3, COL_L + 0.02, 0.51, r"③  由 $\cos(-u)=\cos u$ 得", 13.5, "#3A4552")
add_line(9.9, COL_L + 0.06, 0.42, r"$f(-x)=-\int_{0}^{x} e^{\cos u}\,\mathrm{d}u=-f(x)$")
add_line(11.1, COL_L + 0.02, 0.32, r"④  故 $f$ 为奇函数，且 $f'(x)=e^{\cos x}>0$", 13.5, OK)

add_line(6.5, COL_R, 0.90, r"第二步　$g(x)$ 的奇偶性", 17, ACCENT, "bold")
add_line(7.2, COL_R + 0.02, 0.80,
         r"①  $g(-x)=\int_{0}^{-\sin x} e^{t^{2}}\,\mathrm{d}t$")
add_line(7.9, COL_R + 0.02, 0.70, r"②  令 $t=-u$（$\mathrm{d}t=-\mathrm{d}u$）", 13.5, "#3A4552")
add_line(8.5, COL_R + 0.06, 0.61, r"$g(-x)=-\int_{0}^{\sin x} e^{(-u)^{2}}\,\mathrm{d}u$")
add_line(9.6, COL_R + 0.02, 0.51, r"③  由 $(-u)^{2}=u^{2}$ 得", 13.5, "#3A4552")
add_line(10.2, COL_R + 0.06, 0.42, r"$g(-x)=-\int_{0}^{\sin x} e^{u^{2}}\,\mathrm{d}u=-g(x)$")
add_line(11.4, COL_R + 0.02, 0.32, r"④  故 $g$ 也是奇函数", 13.5, OK)

# 一列与二列之间的分隔竖线
sep = plt.Line2D([0.505, 0.505], [0.06, 0.94], color="#E2E8F0", lw=1.2)

# ---------- 第三幕：图像 ----------
ax1 = fig.add_axes([0.08, 0.17, 0.38, 0.58])
ax2 = fig.add_axes([0.56, 0.17, 0.38, 0.58])
plot_objs = []

for ax, Y, name, color in ((ax1, Fx, "f", ACCENT), (ax2, Gx, "g", "#E8590C")):
    Ymirror = -np.interp(-T, T, Y)          # y = -F(-x)，奇函数时与 F 完全重合
    line, = ax.plot([], [], color=color, lw=2.6, zorder=3)
    mirror, = ax.plot([], [], color="#7C8797", lw=1.5, ls=(0, (3, 3)), alpha=0.9, zorder=4)
    dash, = ax.plot([], [], color="#9AA5B1", lw=1.1, ls="--", zorder=1)
    p_main, = ax.plot([], [], "o", ms=9, color=color, zorder=5)
    p_mirr, = ax.plot([], [], "o", ms=7, color=color, markerfacecolor="white",
                      markeredgewidth=2.0, zorder=5)
    lab_p = ax.text(0, 0, r"$P$", fontsize=13, color=color, zorder=6)
    lab_q = ax.text(0, 0, r"$P'$", fontsize=13, color=color, zorder=6)
    ax.axhline(0, color="#B8C0CC", lw=0.9)
    ax.axvline(0, color="#B8C0CC", lw=0.9)
    lim = abs(Y).max() * 1.28
    ax.set_xlim(-3.4, 3.4)
    ax.set_ylim(-lim, lim)
    ax.set_xlabel(r"$x$", fontsize=11, labelpad=2)
    ax.set_title(rf"$y={name}(x)$　实线；虚线 $y=-{name}(-x)$ 与之重合", fontsize=12.5,
                 color="#3A4552", pad=8)
    ax.tick_params(labelsize=9, colors="#7A8694", length=3)
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)
    for sp in ("left", "bottom"):
        ax.spines[sp].set_color("#C6CDD6")
    ax.grid(alpha=0.18, lw=0.8)
    plot_objs.append((ax, Y, Ymirror, line, mirror, dash, p_main, p_mirr, lab_p, lab_q, name))

cap = fig.text(0.5, 0.055, "", fontsize=13.5, color=MUTED, ha="center", va="center")

# ---------- 第四幕：结论 ----------
g_end = [
    fig.text(0.5, 0.62, "答案　C", fontsize=44, color=OK, fontweight="bold",
             ha="center", va="center"),
    fig.text(0.5, 0.47, r"$f(x)$ 与 $g(x)$ 均为奇函数", fontsize=26, color="#21583A",
             ha="center", va="center"),
    fig.text(0.5, 0.36, r"换元 $t=-u$ 只翻转上下限符号，不改变被积函数，故 $F(-x)=-F(x)$ 同时成立",
             fontsize=15, color=MUTED, ha="center", va="center"),
]


def frame(t):
    # 第一幕
    a1 = window(t, 0.3, 5.6)
    for txt in g_title:
        txt.set_alpha(a1)

    # 第二幕
    a2 = window(t, 5.4, 20.0)
    for t_start, txt in g_steps:
        txt.set_alpha(a2 * smooth(t, t_start, 0.45))
    sep.set_alpha(a2 * 0.9)
    if a2 > 0.01:
        if sep not in fig.lines:
            fig.add_artist(sep)
    elif sep in fig.lines:
        sep.remove()

    # 第三幕
    a3 = window(t, 19.6, 29.0, 0.6)
    show = a3 > 0.01
    for ax in (ax1, ax2):
        ax.set_visible(show)
    for ax, Y, Ymirror, line, mirror, dash, p_main, p_mirr, lab_p, lab_q, name in plot_objs:
        if not show:
            continue
        prog = smooth(t, 20.3, 2.4)                    # 曲线从左到右绘出
        k = int(len(T) * prog)
        line.set_data(T[:k], Y[:k])
        mirror.set_data(T[:k], Ymirror[:k])
        line.set_alpha(a3)
        mirror.set_alpha(a3 * 0.75)
        if prog > 0.99:
            # 对称点沿曲线往返移动，始终避开原点以免标签重叠
            x0 = 1.5 - 0.95 * np.cos((t - 23.0) * 0.9)
            y0 = float(np.interp(x0, T, Y))
            p_main.set_data([x0], [y0])
            p_mirr.set_data([-x0], [-y0])
            dash.set_data([x0, -x0], [y0, -y0])
            for obj in (p_main, p_mirr, dash, lab_p, lab_q):
                obj.set_alpha(a3)
            lab_p.set_position((x0 + 0.12, y0 + 0.06))
            lab_q.set_position((-x0 - 0.12, -y0 - 0.10))
            lab_p.set_ha("left")
            lab_q.set_ha("right")
        else:
            for obj in (p_main, p_mirr, dash, lab_p, lab_q):
                obj.set_alpha(0)

    if 20 < t < 30:
        cap.set_text(r"两条曲线都关于原点中心对称：$P(x_0,y_0)$ 与 $P'(-x_0,-y_0)$ 始终同时落在曲线上")
        cap.set_alpha(a3)
    else:
        cap.set_alpha(0)

    # 第四幕
    a4 = smooth(t, 28.6, 0.8)
    for txt in g_end:
        txt.set_alpha(a4)

    return []


time_axis = np.arange(0, DURATION, 1 / FPS)
ani = FuncAnimation(fig, frame, frames=time_axis, interval=1000 / FPS, blit=False)

out = os.path.join(OUT_DIR, "2024数一_q01_讲解.mp4")
writer = FFMpegWriter(fps=FPS, codec="libx264", bitrate=3200,
                      extra_args=["-pix_fmt", "yuv420p", "-preset", "medium"])
frame(0)
ani.save(out, writer=writer, dpi=100)
plt.close(fig)
print("saved:", out, os.path.getsize(out) // 1024, "KB")
