"""Assemble the 5 December 2026 broadsheet page and render page.png.

One 1024x1024 sheet in the franchise system: cream paper, giant serif
date masthead, red kicker, the day in UTC as a flowing wire line, the
day in numbers, thirteen illustrated panels in three tiers (two wide,
six mid, five mini) — each panel carrying a data ribbon with the story's
hardest verified number — a dot-grid world map beside the DATE CHECK
box, twenty one-liners in four columns, and a chip-legend footer.

Every block is laid out with measured heights: text is wrapped with the
real PIL fonts before it is drawn, rows take the height of their
tallest member, and the builder prints the final cursor so an
over-tall page is caught before it ships.
"""

import sys
from pathlib import Path
from xml.sax.saxutils import escape

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(Path.home() / "workspace" / "news-image-kit"))

from PIL import ImageFont  # noqa: E402

import scenes  # noqa: E402
import stories  # noqa: E402
import worldmap  # noqa: E402

PAGE = 1024
MARGIN = 26
WIDTH = PAGE - 2 * MARGIN

PAPER = "#f7f2e7"
INK = "#1a2332"
RED = "#b33a2b"
MUTED = "#5a6a7d"
RULE = "#c9bfa8"

FONT_DIR = Path("/usr/share/fonts/truetype/dejavu")
SERIF_B = str(FONT_DIR / "DejaVuSerif-Bold.ttf")
SERIF = str(FONT_DIR / "DejaVuSerif.ttf")
SANS = str(FONT_DIR / "DejaVuSans.ttf")
SANS_B = str(FONT_DIR / "DejaVuSans-Bold.ttf")

CHIP_FILL = {"CONFIRMED": "#2e6b34", "OFFICIAL": "#27407c",
             "REPORTED": "#b07a1e"}

# Each scene is composed on a 620x300 canvas; a panel shows a wide
# band of it whose height follows the panel's aspect ratio. The
# band's top edge per scene, chosen so the subject sits in frame.
CROP_TOP = {"blast": 150, "gavel": 80, "summit": 60, "mine": 130,
            "jet": 90, "missile": 80, "fire": 200, "asteroid": 100,
            "storm": 150, "vote": 100, "tree": 60, "stadium": 80,
            "pitch": 110}

# Schematic nudges for pins whose true positions would overlap.
PIN_NUDGE = {3: (12, -8), 5: (10, 8), 6: (-12, 6), 8: (10, -6),
             11: (-8, -8), 12: (8, 8), 13: (-10, 6)}

_fonts = {}


def font(path, size):
    key = (path, size)
    if key not in _fonts:
        _fonts[key] = ImageFont.truetype(path, size)
    return _fonts[key]


def wrap(text, path, size, max_width):
    """Greedy word wrap measured with the real font."""
    f = font(path, size)
    lines, cur = [], ""
    for word in text.split():
        trial = f"{cur} {word}".strip()
        if f.getlength(trial) <= max_width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(x, y, lines, path, size, fill=INK, anchor="start",
               weight="", lh=None, spacing=""):
    """One SVG <text> per line, first baseline at y.

    Returns (markup, bottom): bottom is the last baseline plus a
    descender allowance, the visual foot of the block.
    """
    lh = lh or round(size * 1.22)
    stem = Path(path).stem
    family = "DejaVu Sans" if "Sans" in stem else "DejaVu Serif"
    if stem.endswith("-Bold"):
        weight = "bold"
    out = []
    for line in lines:
        attrs = (f'x="{x}" y="{y}" font-family="{family}" '
                 f'font-size="{size}" fill="{fill}" text-anchor="{anchor}"')
        if weight:
            attrs += f' font-weight="{weight}"'
        if spacing:
            attrs += f' letter-spacing="{spacing}"'
        out.append(f"<text {attrs}>{escape(line)}</text>")
        y += lh
    return "".join(out), y - lh + max(3, round(size * 0.3))


class Page:
    def __init__(self):
        self.parts = [f'<rect x="0" y="0" width="{PAGE}" height="{PAGE}" '
                      f'fill="{PAPER}"/>']
        self.y = 0

    def add(self, markup):
        self.parts.append(markup)

    def svg(self):
        body = "\n".join(self.parts)
        return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{PAGE}" '
                f'height="{PAGE}" viewBox="0 0 {PAGE} {PAGE}">{body}</svg>')


def masthead(pg):
    ed = stories.EDITION
    pg.y = 28
    m, _ = text_block(MARGIN, pg.y, [ed["kicker"]], SANS_B, 15, RED,
                      weight="bold", spacing="4")
    pg.add(m)
    m, _ = text_block(PAGE - MARGIN, pg.y,
                      ["ONE DAY · ONE PAGE · EVERY STORY SOURCED"],
                      SANS_B, 10.5, MUTED, anchor="end", weight="bold",
                      spacing="1")
    pg.add(m)
    pg.y += 50
    m, _ = text_block(PAGE / 2, pg.y, [ed["date_line"]], SERIF_B, 46, INK,
                      anchor="middle", weight="bold")
    pg.add(m)
    pg.y += 14
    m, _ = text_block(PAGE / 2, pg.y, [ed["counters"]], SANS_B, 12.5, INK,
                      anchor="middle", weight="bold", spacing="2")
    pg.add(m)
    pg.y += 7
    pg.add(f'<rect x="{MARGIN}" y="{pg.y}" width="{WIDTH}" height="3" fill="{INK}"/>')
    pg.add(f'<rect x="{MARGIN}" y="{pg.y + 5}" width="{WIDTH}" height="1.2" fill="{INK}"/>')
    pg.y += 10


def utc_line(pg):
    lead = "THE DAY IN UTC — "
    items = "  ·  ".join(f"{t} {label}" for t, label in stories.DAY_IN_UTC)
    lines = wrap(lead + items, SANS, 10, WIDTH)[:2]
    m, bottom = text_block(MARGIN, pg.y + 10, lines, SANS, 10, INK, lh=13)
    pg.add(m)
    pg.y = bottom + 3
    pg.add(f'<rect x="{MARGIN}" y="{pg.y}" width="{WIDTH}" height="1.2" fill="{RULE}"/>')
    pg.y += 6


def numbers_strip(pg):
    items = stories.DAY_IN_NUMBERS
    col_w = WIDTH / len(items)
    top = pg.y
    for i, (num, label) in enumerate(items):
        x = MARGIN + i * col_w + 4
        m, _ = text_block(x, top + 21, [num], SERIF_B, 23, INK, weight="bold")
        pg.add(m)
        lines = wrap(label, SANS, 9, col_w - 10)[:2]
        m, _ = text_block(x, top + 33, lines, SANS, 8.5, MUTED, lh=10)
        pg.add(m)
        if i:
            pg.add(f'<line x1="{MARGIN + i * col_w}" y1="{top + 2}" '
                   f'x2="{MARGIN + i * col_w}" y2="{top + 38}" '
                   f'stroke="{RULE}" stroke-width="1"/>')
    pg.y += 42
    pg.add(f'<rect x="{MARGIN}" y="{pg.y}" width="{WIDTH}" height="1.2" fill="{RULE}"/>')
    pg.y += 6


# tier -> (scene height, headline size/lh, body size/lh, body max lines)
TIERS = {
    "A": (46, 17, 20, 10.5, 13, 2),
    "B": (40, 15, 18, 10, 12.5, 3),
    "C": (25, 12, 14.5, 9, 11, 3),
}


def panel(pg, x, y, w, story, tier):
    """One illustrated panel at (x, y); returns the y under it."""
    scene_h, hs, hlh, bs, blh, bmax = TIERS[tier]
    scene_svg = scenes.SCENES[story["scene"]](p=f"s{story['n']}")
    top = CROP_TOP[story["scene"]]
    vb_h = 620 * scene_h / w  # band height that fills the strip exactly
    pg.add(f'<svg x="{x}" y="{y}" width="{w}" height="{scene_h}" '
           f'viewBox="0 {top} 620 {vb_h:.0f}" '
           f'preserveAspectRatio="xMidYMid slice">{scene_svg}</svg>')
    # number badge and place label ride on the scene, broadsheet style
    pg.add(f'<rect x="{x}" y="{y}" width="21" height="21" fill="{RED}"/>')
    m, _ = text_block(x + 10.5, y + 15, [str(story["n"])], SANS_B, 12.5,
                      "#ffffff", anchor="middle", weight="bold")
    pg.add(m)
    pw = font(SANS_B, 10).getlength(story["place"]) + 14
    pg.add(f'<rect x="{x + w - pw}" y="{y}" width="{pw}" height="19" '
           f'fill="{PAPER}" opacity="0.88"/>')
    m, _ = text_block(x + w - 7, y + 13.5, [story["place"]], SANS_B, 9.5,
                      RED, anchor="end", weight="bold", spacing="0.5")
    pg.add(m)
    # data ribbon: the story's hardest number, laid over the scene foot
    ribbon = story["ribbon"]
    pg.add(f'<rect x="{x}" y="{y + scene_h - 15}" width="{w}" height="15" '
           f'fill="{RED}" opacity="0.92"/>')
    m, _ = text_block(x + 6, y + scene_h - 4, [ribbon], SANS_B, 9,
                      "#ffffff", weight="bold", spacing="0.5")
    pg.add(m)
    cy = y + scene_h + 5
    lines = wrap(story["headline"], SERIF_B, hs, w)[:3]
    m, bottom = text_block(x, cy + hs - 2, lines, SERIF_B, hs, INK,
                           weight="bold", lh=hlh)
    pg.add(m)
    cy = bottom + 3
    lines = wrap(story["body"], SANS, bs, w)[:bmax]
    m, bottom = text_block(x, cy + bs - 2, lines, SANS, bs, INK, lh=blh)
    pg.add(m)
    cy = bottom + 3
    chip = story["chip"]
    pg.add(f'<circle cx="{x + 4}" cy="{cy + 3}" r="4" fill="{CHIP_FILL[chip]}"/>')
    meta = f'{chip}   SOURCES  {story["sources"]}'
    if font(SANS_B, 9).getlength(meta) > w - 13:
        # mini panels: chip on its own line, sources wrapped beneath
        m, bottom = text_block(x + 13, cy + 6, [chip], SANS_B, 8.5, MUTED,
                               weight="bold")
        pg.add(m)
        src_lines = wrap(f'SOURCES  {story["sources"]}', SANS_B, 9,
                         w - 13)[:2]
        m, bottom = text_block(x + 13, bottom + 9, src_lines, SANS_B, 8.5,
                               MUTED, weight="bold", lh=10.5)
        pg.add(m)
    else:
        m, bottom = text_block(x + 13, cy + 6, [meta], SANS_B, 8.5, MUTED,
                               weight="bold")
        pg.add(m)
    return bottom + 2


def panel_rows(pg):
    panels = stories.PANELS
    # tier A: two wide panels
    w = (WIDTH - 10) / 2
    bottoms = [panel(pg, MARGIN, pg.y, w, panels[0], "A"),
               panel(pg, MARGIN + w + 10, pg.y, w, panels[1], "A")]
    pg.y = max(bottoms) + 3
    # tier B: two rows of three
    w = (WIDTH - 20) / 3
    for row in range(2):
        bottoms = []
        for c in range(3):
            story = panels[2 + row * 3 + c]
            bottoms.append(panel(pg, MARGIN + c * (w + 10), pg.y, w,
                                 story, "B"))
        pg.y = max(bottoms) + 3
    # tier C: five mini panels
    w = (WIDTH - 40) / 5
    bottoms = []
    for c in range(5):
        bottoms.append(panel(pg, MARGIN + c * (w + 10), pg.y, w,
                             panels[8 + c], "C"))
    pg.y = max(bottoms) + 3


def world_map(pg, x, y, w, h):
    m, _ = text_block(x, y + 11, ["WHERE IT HAPPENED"], SANS_B, 11, RED,
                      weight="bold", spacing="1.5")
    pg.add(m)
    my = y + 17
    mh = h - 17
    rings = worldmap.load_rings_lonlat()
    proj = []
    for ring in rings:
        pts = [worldmap.project(lon, lat, w, mh) for lon, lat in ring]
        proj.append((pts, worldmap._ring_bbox(pts)))
    dots = worldmap.dot_grid(proj, spacing=5.6, w=w, h=mh)
    out = [f'<g transform="translate({x},{my})">']
    for dx, dy in dots:
        out.append(f'<circle cx="{dx}" cy="{dy}" r="1.6" fill="#b9ac8e"/>')
    for n, lon, lat in stories.PINS:
        px, py = worldmap.project(lon, lat, w, mh)
        dx, dy = PIN_NUDGE.get(n, (0, 0))
        px, py = px + dx, py + dy
        out.append(f'<circle cx="{px}" cy="{py}" r="8.2" fill="{RED}"/>')
        out.append(f'<text x="{px}" y="{py + 3.2}" font-family="DejaVu Sans" '
                   f'font-size="9" font-weight="bold" fill="#ffffff" '
                   f'text-anchor="middle">{n}</text>')
    out.append("</g>")
    pg.add("".join(out))
    m, _ = text_block(x, y + h - 1,
                      ["Pins mark the panel stories. " +
                       stories.REGION_COUNTS], SANS, 8.5, MUTED)
    pg.add(m)


def date_check(pg, x, y, w):
    m, _ = text_block(x, y + 11,
                      ["DATE CHECK — LEFT OUT ON PURPOSE"], SANS_B, 11,
                      RED, weight="bold", spacing="1.5")
    pg.add(m)
    body = " · ".join(stories.DATE_CHECK)
    lines = wrap(f"All first reported 3–4 December: {body}.", SANS, 10,
                 w)[:5]
    m, bottom = text_block(x, y + 27, lines, SANS, 9.5, INK, lh=12)
    pg.add(m)
    lines = ["Each was a big story — of another day. This page carries "
             "5 December only, dated by when events happened or were "
             "first reported, in any time zone."]
    lines = wrap(lines[0], SANS, 10, w)[:3]
    m, _ = text_block(x, bottom + 13, lines, SANS, 9.5, MUTED, lh=12)
    pg.add(m)


def map_row(pg):
    h = 136
    world_map(pg, MARGIN, pg.y, 400, h)
    date_check(pg, MARGIN + 424, pg.y, WIDTH - 424)
    pg.y += h + 2


def one_liners(pg):
    pg.add(f'<rect x="{MARGIN}" y="{pg.y}" width="{WIDTH}" height="1.2" fill="{RULE}"/>')
    pg.y += 10
    m, _ = text_block(MARGIN, pg.y,
                      ["THE REST OF THE DAY — IN ONE LINE EACH"],
                      SANS_B, 11, RED, weight="bold", spacing="1.5")
    pg.add(m)
    pg.y += 4
    cols = 4
    gap = 12
    w = (WIDTH - (cols - 1) * gap) / cols
    items = stories.ONE_LINERS
    for row_start in range(0, len(items), cols):
        row = items[row_start:row_start + cols]
        bottoms = []
        for c, (n, head, src) in enumerate(row):
            x = MARGIN + c * (w + gap)
            lines = wrap(f"{n}. {head} — {src}", SANS, 9, w)[:3]
            m, bottom = text_block(x, pg.y + 9, lines, SANS, 9, INK,
                                   lh=11)
            pg.add(m)
            bottoms.append(bottom)
        pg.y = max(bottoms) + 2.5


def footer(pg):
    pg.add(f'<rect x="{MARGIN}" y="{pg.y}" width="{WIDTH}" height="1.2" fill="{RULE}"/>')
    pg.y += 12
    left = ("CHIPS: ● CONFIRMED = TWO OR MORE OUTLETS · ● OFFICIAL = ON "
            "THE RECORD · ● REPORTED = ONE OUTLET")
    m, _ = text_block(MARGIN, pg.y, [left], SANS_B, 8.5, MUTED, weight="bold")
    pg.add(m)
    m, _ = text_block(PAGE - MARGIN, pg.y,
                      ["DRAWN BY PROGRAM · SOURCES BENEATH EVERY STORY"],
                      SANS_B, 8.5, MUTED, anchor="end", weight="bold")
    pg.add(m)
    pg.y += 4


def build():
    pg = Page()
    masthead(pg)
    utc_line(pg)
    numbers_strip(pg)
    panel_rows(pg)
    map_row(pg)
    one_liners(pg)
    footer(pg)
    print(f"final cursor y = {pg.y} (page {PAGE})")
    return pg.svg()


def main():
    svg = build()
    (HERE / "page.svg").write_text(svg, encoding="utf-8")
    import cairosvg
    cairosvg.svg2png(bytestring=svg.encode("utf-8"),
                     write_to=str(HERE / "page.png"),
                     output_width=PAGE, output_height=PAGE)
    data = (HERE / "page.png").read_bytes()
    print(f"page.png: {len(data)} bytes")


if __name__ == "__main__":
    main()
