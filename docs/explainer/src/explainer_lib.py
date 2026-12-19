"""Shared drawing helpers for the layperson explainer (PNG diagrams and GIF frames).

Canvas is 192 x 108 units (16:9). Rendered at dpi 10 per unit -> 1920 x 1080 px.
Only matplotlib + Pillow are needed (dev-only, not part of the app's requirements).
"""

from __future__ import annotations

import textwrap

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib import font_manager  # noqa: E402
from matplotlib.patches import (  # noqa: E402
    Circle, FancyArrowPatch, FancyBboxPatch, Polygon, Rectangle, Wedge,
)

# ---- palette -----------------------------------------------------------------
NAVY = "#0F2B46"      # dominant: headings, dark panels
TEAL = "#1C7293"      # secondary: flows, agents
TEAL_LIGHT = "#D7EAF2"
AMBER = "#F4A259"     # accent: the thing to look at
AMBER_LIGHT = "#FDEBD6"
GREEN = "#2E8B57"
GREEN_LIGHT = "#DDF2E6"
RED = "#C0392B"
RED_LIGHT = "#F8DCD8"
GREY = "#6B7A8A"
GREY_LIGHT = "#E9EEF3"
PAPER = "#F6F8FA"
WHITE = "#FFFFFF"
INK = "#1B2A3A"

W, H = 192, 108

_available = {f.name for f in font_manager.fontManager.ttflist}
FONT = "Arial" if "Arial" in _available else "DejaVu Sans"
MONO = "Courier New" if "Courier New" in _available else "DejaVu Sans Mono"
plt.rcParams["font.family"] = FONT


def new_canvas(bg: str = PAPER):
    fig = plt.figure(figsize=(W / 10, H / 10), dpi=100)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, W)
    ax.set_ylim(0, H)
    ax.axis("off")
    fig.patch.set_facecolor(bg)
    return fig, ax


def save(fig, path, dpi=100):
    fig.savefig(path, dpi=dpi, facecolor=fig.get_facecolor())
    plt.close(fig)


# ---- text ----------------------------------------------------------------------
def text(ax, x, y, s, size=10, color=INK, ha="left", va="top", weight="normal",
         wrap=None, style="normal", lh=1.25, alpha=1.0, zorder=5, mono=False):
    if wrap:
        s = "\n".join(textwrap.fill(p, wrap) for p in s.split("\n"))
    return ax.text(x, y, s, fontsize=size, color=color, ha=ha, va=va, weight=weight,
                   style=style, linespacing=lh, alpha=alpha, zorder=zorder,
                   fontfamily=MONO if mono else FONT)


def title(ax, main, sub=None, color=NAVY):
    text(ax, 8, 102, main, size=30, color=color, weight="bold")
    if sub:
        text(ax, 8, 94.5, sub, size=14, color=GREY)


REPO_URL = "https://github.com/apoorvaditya-varma/sentinel-ops-rag-platform"


def footer(ax, s="Sentinel Ops RAG Platform  |  explainer for non-technical readers"):
    text(ax, 8, 3.5, s + "  |  " + REPO_URL, size=8.5, color=GREY, va="bottom")


# ---- shapes --------------------------------------------------------------------
def box(ax, x, y, w, h, fc=WHITE, ec=GREY_LIGHT, lw=1.5, radius=2.0, zorder=2, alpha=1.0, ls="-"):
    p = FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0,rounding_size={radius}",
                       fc=fc, ec=ec, lw=lw, zorder=zorder, alpha=alpha, linestyle=ls)
    ax.add_patch(p)
    return p


def arrow(ax, x1, y1, x2, y2, color=TEAL, lw=2.5, style="-|>", ms=18, zorder=3, rad=0.0, ls="-"):
    p = FancyArrowPatch((x1, y1), (x2, y2), arrowstyle=style, mutation_scale=ms,
                        color=color, lw=lw, zorder=zorder, linestyle=ls,
                        connectionstyle=f"arc3,rad={rad}")
    ax.add_patch(p)
    return p


def badge(ax, x, y, s, fc=AMBER, color=NAVY, size=9, pad=1.2, zorder=6, weight="bold"):
    """Small rounded label centred on (x, y)."""
    t = ax.text(x, y, s, fontsize=size, color=color, ha="center", va="center", weight=weight,
                zorder=zorder + 1,
                bbox=dict(boxstyle=f"round,pad={pad * 0.35},rounding_size=0.8", fc=fc, ec="none"))
    return t


def number_bubble(ax, x, y, n, r=2.4, fc=NAVY, color=WHITE, size=12):
    ax.add_patch(Circle((x, y), r, fc=fc, ec="none", zorder=6))
    ax.text(x, y, str(n), fontsize=size, color=color, ha="center", va="center", weight="bold", zorder=7)


def check_mark(ax, x, y, s=2.2, color=GREEN, lw=3):
    ax.plot([x - s * 0.8, x - s * 0.15, x + s], [y, y - s * 0.7, y + s * 0.8], color=color, lw=lw,
            solid_capstyle="round", zorder=7)


def cross_mark(ax, x, y, s=1.8, color=RED, lw=3):
    ax.plot([x - s, x + s], [y - s, y + s], color=color, lw=lw, solid_capstyle="round", zorder=7)
    ax.plot([x - s, x + s], [y + s, y - s], color=color, lw=lw, solid_capstyle="round", zorder=7)


# ---- icons (all built from simple shapes) ---------------------------------------
def doc_icon(ax, x, y, w=8, h=10, fc=WHITE, ec=NAVY, label=None, label_fc=TEAL, lines=True, zorder=4):
    """Document with folded corner, bottom-left at (x, y)."""
    fold = w * 0.3
    pts = [(x, y), (x + w, y), (x + w, y + h - fold), (x + w - fold, y + h), (x, y + h)]
    ax.add_patch(Polygon(pts, closed=True, fc=fc, ec=ec, lw=1.6, zorder=zorder))
    ax.add_patch(Polygon([(x + w - fold, y + h), (x + w - fold, y + h - fold), (x + w, y + h - fold)],
                         closed=True, fc=GREY_LIGHT, ec=ec, lw=1.2, zorder=zorder + 1))
    if lines:
        for i in range(3):
            yy = y + h * (0.62 - i * 0.16)
            ax.plot([x + w * 0.18, x + w * (0.82 - 0.15 * (i == 2))], [yy, yy], color=GREY, lw=1.4,
                    zorder=zorder + 1, solid_capstyle="round")
    if label:
        ax.text(x + w / 2, y + h * 0.17, label, fontsize=max(6, w * 0.9), color=WHITE, ha="center",
                va="center", weight="bold", zorder=zorder + 2,
                bbox=dict(boxstyle="round,pad=0.25,rounding_size=0.5", fc=label_fc, ec="none"))


def table_icon(ax, x, y, w=10, h=8, fc=WHITE, ec=NAVY, zorder=4, head=TEAL):
    ax.add_patch(Rectangle((x, y), w, h, fc=fc, ec=ec, lw=1.6, zorder=zorder))
    ax.add_patch(Rectangle((x, y + h * 0.75), w, h * 0.25, fc=head, ec=ec, lw=1.6, zorder=zorder + 1))
    for i in (1, 2):
        ax.plot([x, x + w], [y + h * 0.25 * i, y + h * 0.25 * i], color=ec, lw=1, zorder=zorder + 1)
    for j in (1, 2):
        ax.plot([x + w * j / 3, x + w * j / 3], [y, y + h], color=ec, lw=1, zorder=zorder + 1)


def person_icon(ax, x, y, s=6, color=TEAL, zorder=4):
    """Head + shoulders, centred at (x, y) with total height ~ s*2."""
    ax.add_patch(Circle((x, y + s * 0.55), s * 0.38, fc=color, ec="none", zorder=zorder))
    ax.add_patch(Wedge((x, y - s * 0.55), s * 0.85, 0, 180, fc=color, ec="none", zorder=zorder))


def shield_icon(ax, x, y, s=8, fc=NAVY, ec=NAVY, zorder=4, check=True):
    pts = [(x - s * 0.6, y + s * 0.7), (x + s * 0.6, y + s * 0.7), (x + s * 0.6, y),
           (x, y - s * 0.8), (x - s * 0.6, y)]
    ax.add_patch(Polygon(pts, closed=True, fc=fc, ec=ec, lw=1.5, zorder=zorder))
    if check:
        ax.plot([x - s * 0.28, x - s * 0.05, x + s * 0.32], [y + s * 0.05, y - s * 0.22, y + s * 0.3],
                color=WHITE, lw=max(2, s * 0.3), solid_capstyle="round", zorder=zorder + 1)


def magnifier_icon(ax, x, y, s=5, color=TEAL, zorder=4):
    ax.add_patch(Circle((x, y), s * 0.6, fc=WHITE, ec=color, lw=max(2, s * 0.35), zorder=zorder))
    ax.plot([x + s * 0.42, x + s * 1.0], [y - s * 0.42, y - s * 1.0], color=color, lw=max(2, s * 0.45),
            solid_capstyle="round", zorder=zorder)


def gear_icon(ax, x, y, s=5, color=NAVY, zorder=4, teeth=8):
    import math
    pts = []
    for i in range(teeth * 2):
        ang = math.pi * i / teeth
        r = s if i % 2 == 0 else s * 0.72
        pts.append((x + r * math.cos(ang), y + r * math.sin(ang)))
    ax.add_patch(Polygon(pts, closed=True, fc=color, ec="none", zorder=zorder))
    ax.add_patch(Circle((x, y), s * 0.3, fc=WHITE, ec="none", zorder=zorder + 1))


def chat_bubble(ax, x, y, w, h, s, fc=WHITE, ec=TEAL, size=10, color=INK, tail="left", zorder=4,
                wrap=None, weight="normal"):
    box(ax, x, y, w, h, fc=fc, ec=ec, lw=1.6, radius=2.2, zorder=zorder)
    if tail == "left":
        ax.add_patch(Polygon([(x + 4, y), (x + 8, y), (x + 3, y - 3)], fc=fc, ec=ec, lw=1.6, zorder=zorder))
        ax.plot([x + 4.2, x + 7.8], [y, y], color=fc, lw=2.5, zorder=zorder + 1)
    elif tail == "right":
        ax.add_patch(Polygon([(x + w - 8, y), (x + w - 4, y), (x + w - 3, y - 3)], fc=fc, ec=ec, lw=1.6,
                             zorder=zorder))
        ax.plot([x + w - 7.8, x + w - 4.2], [y, y], color=fc, lw=2.5, zorder=zorder + 1)
    text(ax, x + 2.5, y + h - 2, s, size=size, color=color, wrap=wrap, weight=weight, zorder=zorder + 2)


def shelf_icon(ax, x, y, w=14, h=10, zorder=4):
    """A set of library shelves with books: the search index."""
    ax.add_patch(Rectangle((x, y), w, h, fc=WHITE, ec=NAVY, lw=1.6, zorder=zorder))
    for row in range(2):
        yy = y + row * h / 2
        ax.plot([x, x + w], [yy + h / 2, yy + h / 2], color=NAVY, lw=1.6, zorder=zorder + 1)
        bx = x + 1
        cols = [TEAL, AMBER, NAVY, GREEN, TEAL, RED, AMBER]
        i = 0
        while bx + 1.6 < x + w - 0.8:
            bw = 1.4 + (i % 3) * 0.4
            bh = h / 2 - 1.2 - (i % 2) * 0.7
            ax.add_patch(Rectangle((bx, yy + 0.3), bw, bh, fc=cols[i % len(cols)], ec="none",
                                   zorder=zorder + 1))
            bx += bw + 0.5
            i += 1


def stamp(ax, x, y, s, color=GREEN, size=10, angle=-12):
    ax.text(x, y, s, fontsize=size, color=color, ha="center", va="center", weight="bold", rotation=angle,
            zorder=9, bbox=dict(boxstyle="round,pad=0.4,rounding_size=0.6", fc="none", ec=color, lw=2.5))


def card(ax, x, y, w, h, heading, body, fc=WHITE, ec=GREY_LIGHT, head_color=NAVY, body_size=10.5,
         wrap=34, head_size=14, icon=None, zorder=2, pad=3):
    box(ax, x, y, w, h, fc=fc, ec=ec, zorder=zorder)
    ty = y + h - pad
    if icon:
        icon(ax, x + pad + 3.5, ty - 3.5)
        text(ax, x + pad + 8.5, ty, heading, size=head_size, color=head_color, weight="bold", zorder=zorder + 2)
        ty -= 8
    else:
        text(ax, x + pad, ty, heading, size=head_size, color=head_color, weight="bold", zorder=zorder + 2)
        ty -= head_size * 0.55 + 1.5
    text(ax, x + pad, ty, body, size=body_size, color=INK, wrap=wrap, zorder=zorder + 2)
