"""Flat editorial SVG scenes for the 5 December 2026 broadsheet.

Authored fresh in this session on the kit's grammar (skeleton, primitive
masses, back-to-front layers, tinted shadows, no black or grey shadows).
Every scene is drawn on a 620x300 canvas; the page crops a band of it.
Each function returns inner SVG markup for one panel.
"""


def _sky(p, top, bottom):
    return (f'<defs><linearGradient id="{p}sky" x1="0" y1="0" x2="0" '
            f'y2="1"><stop offset="0" stop-color="{top}"/>'
            f'<stop offset="1" stop-color="{bottom}"/></linearGradient>'
            f'</defs><rect x="0" y="0" width="620" height="300" '
            f'fill="url(#{p}sky)"/>')


def _ground(p, y, color):
    return (f'<rect x="0" y="{y}" width="620" height="{300 - y}" '
            f'fill="{color}"/>')


def _smoke(p, x, y, s, color="#8a7f8d"):
    return (f'<circle cx="{x}" cy="{y}" r="{s}" fill="{color}" '
            f'opacity="0.85"/><circle cx="{x + s}" cy="{y - s * 0.4}" '
            f'r="{s * 0.8}" fill="{color}" opacity="0.7"/>'
            f'<circle cx="{x - s}" cy="{y - s * 0.3}" r="{s * 0.7}" '
            f'fill="{color}" opacity="0.6"/>')


def _flame(p, x, y, s):
    return (f'<path d="M{x},{y} C{x - s},{y - s * 0.4} {x - s * 0.7},'
            f'{y - s * 1.6} {x},{y - s * 2.1} C{x + s * 0.7},'
            f'{y - s * 1.6} {x + s},{y - s * 0.4} {x},{y} Z" '
            f'fill="#e07b39"/><path d="M{x},{y} C{x - s * 0.5},'
            f'{y - s * 0.3} {x - s * 0.35},{y - s} {x},{y - s * 1.3} '
            f'C{x + s * 0.35},{y - s} {x + s * 0.5},{y - s * 0.3} {x},{y} Z" '
            f'fill="#f2c14e"/>')


def blast(p):
    """Night skyline under a missile barrage: orange bursts, smoke."""
    return (_sky(p, "#2b3247", "#e8a06a")
            + '<rect x="0" y="180" width="620" height="120" fill="#3a2f3d"/>'
            + ''.join(
                f'<rect x="{x}" y="{h}" width="46" height="{300 - h}" '
                f'fill="#241f2e"/>'
                for x, h in [(20, 210), (90, 190), (160, 220), (240, 185),
                             (320, 215), (400, 195), (470, 225), (540, 200)])
            + _flame(p, 120, 190, 26) + _flame(p, 430, 200, 30)
            + _smoke(p, 120, 120, 34) + _smoke(p, 430, 110, 38)
            + '<circle cx="520" cy="60" r="10" fill="#f2c14e"/>'
            + '<path d="M180,40 L260,140 M330,30 L400,150" stroke="#f2c14e" '
            'stroke-width="3" stroke-dasharray="10 8"/>'
            + '<circle cx="260" cy="140" r="7" fill="#e07b39"/>'
            + '<circle cx="400" cy="150" r="7" fill="#e07b39"/>')


def gavel(p):
    """A courthouse column and a gavel: the military court verdict."""
    return (_sky(p, "#dfe8ef", "#b9c9d6")
            + _ground(p, 235, "#8d7f6d")
            + '<rect x="70" y="90" width="480" height="18" fill="#5a6a7d"/>'
            + ''.join(
                f'<rect x="{x}" y="108" width="34" height="127" '
                f'fill="#e8e2d2"/>' for x in (110, 210, 310, 410))
            + '<rect x="70" y="235" width="480" height="14" fill="#5a6a7d"/>'
            + '<polygon points="310,30 480,90 140,90" fill="#27407c"/>'
            + '<circle cx="310" cy="62" r="10" fill="#f2c14e"/>'
            + '<g transform="rotate(-24 470 170)">'
            '<rect x="420" y="150" width="110" height="26" rx="6" '
            'fill="#7a4a2b"/><rect x="500" y="158" width="46" height="10" '
            'rx="4" fill="#5a3418"/></g>'
            + '<ellipse cx="470" cy="215" rx="42" ry="9" fill="#c9bfa8"/>'
            + '<ellipse cx="470" cy="212" rx="30" ry="6" fill="#8d7f6d"/>')


def summit(p):
    """Doha Forum stage: podium, flags, a long table of delegates."""
    return (_sky(p, "#e9e2c9", "#c9b98f")
            + _ground(p, 220, "#a08b62")
            + '<rect x="60" y="150" width="500" height="70" fill="#27407c"/>'
            + '<rect x="60" y="150" width="500" height="8" fill="#1a2c55"/>'
            + ''.join(
                f'<rect x="{x}" y="120" width="26" height="30" '
                f'fill="#f7f2e7"/>' for x in (110, 200, 290, 380, 470))
            + ''.join(
                f'<circle cx="{x}" cy="112" r="9" fill="#e8b4a0"/>'
                for x in (123, 213, 303, 393, 483))
            + '<rect x="250" y="40" width="120" height="80" fill="#b33a2b"/>'
            + '<rect x="258" y="48" width="104" height="64" fill="#f7f2e7"/>'
            + '<circle cx="310" cy="80" r="18" fill="#27407c"/>'
            + '<rect x="120" y="60" width="14" height="90" fill="#5a6a7d"/>'
            + '<polygon points="134,60 170,72 134,84" fill="#2e6b34"/>'
            + '<rect x="470" y="60" width="14" height="90" fill="#5a6a7d"/>'
            + '<polygon points="484,60 520,72 484,84" fill="#b33a2b"/>')


def mine(p):
    """Reko Diq: a desert copper mine, terraced pit, trucks, dust."""
    return (_sky(p, "#f2d9a4", "#e0a866")
            + '<polygon points="0,300 180,120 360,300" fill="#b98a54"/>'
            + '<polygon points="260,300 430,90 620,300" fill="#a67c48"/>'
            + _ground(p, 250, "#8a6a42")
            + '<ellipse cx="310" cy="270" rx="150" ry="26" fill="#6b4e2e"/>'
            + '<ellipse cx="310" cy="262" rx="110" ry="18" fill="#54401f"/>'
            + '<ellipse cx="310" cy="256" rx="70" ry="11" fill="#3d2d15"/>'
            + '<rect x="90" y="215" width="70" height="26" fill="#e07b39"/>'
            + '<rect x="100" y="196" width="34" height="20" fill="#f2c14e"/>'
            + '<circle cx="105" cy="244" r="9" fill="#241f2e"/>'
            + '<circle cx="145" cy="244" r="9" fill="#241f2e"/>'
            + _smoke(p, 500, 150, 26, "#c9a06a")
            + '<circle cx="560" cy="55" r="16" fill="#f2c14e"/>')


def jet(p):
    """An F-16 over a strait at dusk, with a rescue vessel below."""
    return (_sky(p, "#3a4a6b", "#e08a5a")
            + '<rect x="0" y="215" width="620" height="85" fill="#2c4a63"/>'
            + '<path d="M0,225 Q155,215 310,228 T620,222 L620,300 L0,300 Z" '
            'fill="#24405a"/>'
            + '<g transform="translate(310 110) rotate(-8)">'
            '<path d="M-110,0 L60,0 L110,-14 L60,10 L-60,12 Z" '
            'fill="#8a94a6"/><path d="M-20,-6 L30,-44 L44,-6 Z" '
            'fill="#6b7688"/><path d="M-40,8 L-10,44 L4,8 Z" fill="#6b7688"/>'
            '<circle cx="70" cy="-2" r="7" fill="#2b3247"/></g>'
            + '<path d="M180,110 L120,150 M440,100 L500,140" stroke="#f7f2e7" '
            'stroke-width="2" stroke-dasharray="6 6" opacity="0.8"/>'
            + '<rect x="430" y="238" width="110" height="20" fill="#e8e2d2"/>'
            + '<rect x="460" y="222" width="50" height="16" fill="#b33a2b"/>'
            + '<circle cx="556" cy="238" r="10" fill="#f2c14e"/>'
            + '<circle cx="60" cy="60" r="12" fill="#f2c14e" opacity="0.9"/>')


def missile(p):
    """A ballistic missile streaking over a city skyline at night."""
    return (_sky(p, "#1f2739", "#5a4a6b")
            + '<rect x="0" y="200" width="620" height="100" fill="#241f2e"/>'
            + ''.join(
                f'<rect x="{x}" y="{h}" width="40" height="{300 - h}" '
                f'fill="#17131f"/>'
                for x, h in [(30, 230), (100, 210), (170, 240), (250, 215),
                             (330, 235), (420, 210), (500, 240), (560, 220)])
            + ''.join(
                f'<rect x="{x}" y="{h}" width="5" height="6" fill="#f2c14e"/>'
                for x, h in [(44, 222), (114, 202), (264, 207), (434, 202),
                             (514, 232)])
            + '<g transform="translate(310 120) rotate(38)">'
            '<rect x="-10" y="-60" width="20" height="110" rx="9" '
            'fill="#c9ccd6"/><polygon points="-10,-60 10,-60 0,-92" '
            'fill="#b33a2b"/><path d="M-10,40 L-26,66 L-10,58 Z" '
            'fill="#8a94a6"/><path d="M10,40 L26,66 L10,58 Z" '
            'fill="#8a94a6"/></g>'
            + _flame(p, 322, 196, 18)
            + '<path d="M310,190 Q300,240 260,280" stroke="#f2c14e" '
            'stroke-width="3" fill="none" opacity="0.7"/>'
            + '<circle cx="80" cy="50" r="8" fill="#f7f2e7"/>')


def fire(p):
    """A highway tunnel mouth with flames and trapped traffic."""
    return (_sky(p, "#3d3a3f", "#8a7f8d")
            + '<rect x="0" y="120" width="620" height="180" fill="#544a42"/>'
            + '<path d="M110,300 L110,190 Q310,60 510,190 L510,300 Z" '
            'fill="#241f2e"/>'
            + '<path d="M160,300 L160,205 Q310,110 460,205 L460,300 Z" '
            'fill="#3a3230"/>'
            + _flame(p, 260, 280, 34) + _flame(p, 330, 285, 28)
            + _flame(p, 300, 250, 20)
            + _smoke(p, 310, 130, 40) + _smoke(p, 250, 100, 30)
            + '<rect x="380" y="252" width="80" height="30" fill="#e07b39"/>'
            + '<rect x="392" y="238" width="56" height="16" fill="#f2c14e"/>'
            + '<circle cx="398" cy="286" r="8" fill="#241f2e"/>'
            + '<circle cx="442" cy="286" r="8" fill="#241f2e"/>'
            + '<rect x="70" y="262" width="56" height="22" fill="#27407c"/>'
            + '<circle cx="86" cy="286" r="7" fill="#241f2e"/>'
            + '<circle cx="112" cy="286" r="7" fill="#241f2e"/>')


def asteroid(p):
    """Tianwen-2 beside the tiny asteroid Kamo'oalewa, stars behind."""
    return ('<rect x="0" y="0" width="620" height="300" fill="#141a2e"/>'
            + ''.join(
                f'<circle cx="{x}" cy="{y}" r="{r}" fill="#f7f2e7"/>'
                for x, y, r in [(60, 50, 2), (140, 90, 1.5), (220, 40, 2),
                                (330, 70, 1.5), (430, 45, 2), (520, 90, 1.5),
                                (580, 40, 2), (90, 150, 1.5), (490, 170, 2),
                                (30, 220, 1.5), (590, 210, 1.5)])
            + '<circle cx="430" cy="160" r="72" fill="#b98a54"/>'
            + '<circle cx="400" cy="130" r="16" fill="#8a6a42"/>'
            + '<circle cx="460" cy="185" r="12" fill="#8a6a42"/>'
            + '<circle cx="445" cy="120" r="8" fill="#a67c48"/>'
            + '<g transform="translate(170 140)">'
            '<rect x="-70" y="-8" width="140" height="16" fill="#c9ccd6"/>'
            '<rect x="-30" y="-26" width="60" height="52" fill="#e8e2d2"/>'
            '<rect x="-110" y="-14" width="36" height="28" fill="#27407c"/>'
            '<rect x="74" y="-14" width="36" height="28" fill="#27407c"/>'
            '<circle cx="0" cy="0" r="10" fill="#f2c14e"/></g>'
            + '<path d="M250,140 Q330,140 358,150" stroke="#f2c14e" '
            'stroke-width="2" stroke-dasharray="5 5"/>'
            + '<circle cx="60" cy="250" r="26" fill="#27407c" opacity="0.7"/>'
            + '<circle cx="60" cy="250" r="16" fill="#2e6b34" opacity="0.7"/>')


def storm(p):
    """Rain over flooded displacement tents in Gaza."""
    return (_sky(p, "#5a6a7d", "#8a9aa8")
            + '<rect x="0" y="200" width="620" height="100" fill="#4a6a7d"/>'
            + ''.join(
                f'<line x1="{x}" y1="{y}" x2="{x - 8}" y2="{y + 26}" '
                f'stroke="#dfe8ef" stroke-width="2.5" opacity="0.8"/>'
                for x, y in [(60, 30), (140, 60), (220, 20), (300, 55),
                             (380, 30), (460, 65), (540, 25), (100, 110),
                             (260, 120), (420, 110), (560, 120)])
            + '<polygon points="90,240 170,170 250,240" fill="#e8e2d2"/>'
            + '<polygon points="270,240 350,165 430,240" fill="#d9cfae"/>'
            + '<polygon points="440,240 520,175 600,240" fill="#e8e2d2"/>'
            + '<rect x="0" y="240" width="620" height="60" fill="#3d5a6b"/>'
            + '<ellipse cx="170" cy="252" rx="90" ry="8" fill="#7fa8b8" '
            'opacity="0.8"/>'
            + '<ellipse cx="430" cy="258" rx="110" ry="9" fill="#7fa8b8" '
            'opacity="0.8"/>'
            + '<path d="M60,220 Q90,200 120,220" stroke="#f7f2e7" '
            'stroke-width="3" fill="none"/>'
            + '<circle cx="540" cy="60" r="18" fill="#c9bfa8" opacity="0.6"/>'
            + '<circle cx="560" cy="52" r="14" fill="#d9cfae" opacity="0.6"/>')


def vote(p):
    """The Gambia's marble ballot: drums, glass marbles, raised hands."""
    return (_sky(p, "#f2e2b8", "#d9a86a")
            + _ground(p, 225, "#a08b62")
            + ''.join(
                f'<g><rect x="{x}" y="150" width="64" height="75" rx="6" '
                f'fill="{c}"/><rect x="{x + 8}" y="140" width="48" '
                f'height="12" rx="4" fill="#5a3418"/>'
                f'<circle cx="{x + 32}" cy="132" r="7" fill="#f7f2e7"/>'
                f'</g>'
                for x, c in [(110, "#2e6b34"), (250, "#b33a2b"),
                             (390, "#27407c")])
            + '<circle cx="142" cy="112" r="9" fill="#e07b39"/>'
            + '<circle cx="282" cy="106" r="9" fill="#f2c14e"/>'
            + '<circle cx="422" cy="112" r="9" fill="#2e6b34"/>'
            + '<circle cx="540" cy="180" r="16" fill="#e8b4a0"/>'
            + '<rect x="524" y="196" width="32" height="40" fill="#27407c"/>'
            + '<rect x="70" y="60" width="120" height="34" fill="#f7f2e7"/>'
            + '<rect x="78" y="68" width="104" height="4" fill="#b33a2b"/>'
            + '<rect x="78" y="78" width="70" height="4" fill="#27407c"/>'
            + '<circle cx="90" cy="250" r="7" fill="#f7f2e7"/>'
            + '<circle cx="300" cy="262" r="7" fill="#e07b39"/>'
            + '<circle cx="480" cy="252" r="7" fill="#f2c14e"/>')


def tree(p):
    """A Christmas tree in a city square, a small drone above it."""
    return (_sky(p, "#2b3247", "#7d8aa8")
            + _ground(p, 240, "#e8e2d2")
            + '<polygon points="310,40 390,150 340,150 420,240 200,240 '
            '280,150 230,150" fill="#2e6b34"/>'
            + '<rect x="298" y="240" width="24" height="26" fill="#7a4a2b"/>'
            + ''.join(
                f'<circle cx="{x}" cy="{y}" r="5" fill="{c}"/>'
                for x, y, c in [(280, 120, "#f2c14e"), (330, 140, "#e07b39"),
                                (300, 170, "#f7f2e7"), (350, 200, "#f2c14e"),
                                (270, 205, "#b33a2b"), (310, 95, "#f2c14e")])
            + '<circle cx="310" cy="36" r="8" fill="#f2c14e"/>'
            + '<g transform="translate(480 70)">'
            '<rect x="-34" y="-6" width="68" height="12" rx="5" '
            'fill="#3a3f4a"/><circle cx="-34" cy="-10" r="9" fill="none" '
            'stroke="#8a94a6" stroke-width="2"/>'
            '<circle cx="34" cy="-10" r="9" fill="none" stroke="#8a94a6" '
            'stroke-width="2"/><circle cx="0" cy="0" r="6" fill="#b33a2b"/>'
            '</g>'
            + '<circle cx="120" cy="250" r="14" fill="#e8b4a0"/>'
            + '<rect x="106" y="264" width="28" height="30" fill="#27407c"/>'
            + '<circle cx="500" cy="250" r="14" fill="#c98a6a"/>'
            + '<rect x="486" y="264" width="28" height="30" fill="#5a3418"/>'
            + '<circle cx="90" cy="60" r="10" fill="#f7f2e7" opacity="0.8"/>')


def stadium(p):
    """Old Trafford at dusk: floodlit stands and a green pitch."""
    return (_sky(p, "#3a4a6b", "#c98a5a")
            + '<rect x="40" y="90" width="540" height="110" fill="#5a2e2e"/>'
            + '<rect x="40" y="90" width="540" height="14" fill="#f7f2e7"/>'
            + ''.join(
                f'<rect x="{x}" y="130" width="18" height="26" '
                f'fill="#e8b4a0"/>' for x in range(60, 560, 34))
            + '<rect x="40" y="200" width="540" height="100" fill="#2e6b34"/>'
            + '<rect x="40" y="200" width="540" height="6" fill="#f7f2e7"/>'
            + '<ellipse cx="310" cy="262" rx="180" ry="14" fill="#3d7d44"/>'
            + '<circle cx="310" cy="120" r="16" fill="#f2c14e"/>'
            + '<rect x="120" y="60" width="60" height="30" fill="#f7f2e7"/>'
            + '<rect x="440" y="60" width="60" height="30" fill="#f7f2e7"/>'
            + '<circle cx="310" cy="248" r="12" fill="#f7f2e7"/>'
            + '<path d="M310,236 L310,260 M298,248 L322,248" stroke="#1a2332" '
            'stroke-width="2"/>')


def pitch(p):
    """A Premier League duel: two players, a ball, a goal frame."""
    return (_sky(p, "#dfe8ef", "#a8c98a")
            + '<rect x="0" y="210" width="620" height="90" fill="#3d7d44"/>'
            + '<rect x="0" y="210" width="620" height="5" fill="#f7f2e7"/>'
            + '<rect x="430" y="110" width="150" height="100" fill="none" '
            'stroke="#f7f2e7" stroke-width="5"/>'
            + '<line x1="430" y1="110" x2="580" y2="110" stroke="#f7f2e7" '
            'stroke-width="5"/>'
            + '<g transform="translate(220 170)">'
            '<circle cx="0" cy="-34" r="13" fill="#e8b4a0"/>'
            '<rect x="-12" y="-22" width="24" height="46" fill="#27407c"/>'
            '<rect x="-12" y="24" width="10" height="34" fill="#1a2332"/>'
            '<rect x="4" y="24" width="10" height="34" fill="#1a2332"/></g>'
            + '<g transform="translate(300 175)">'
            '<circle cx="0" cy="-34" r="13" fill="#c98a6a"/>'
            '<rect x="-12" y="-22" width="24" height="46" fill="#b33a2b"/>'
            '<rect x="-12" y="24" width="10" height="34" fill="#f7f2e7"/>'
            '<rect x="4" y="24" width="10" height="34" fill="#f7f2e7"/></g>'
            + '<circle cx="360" cy="252" r="12" fill="#f7f2e7"/>'
            + '<path d="M360,240 L360,264 M348,252 L372,252" stroke="#1a2332" '
            'stroke-width="2"/>'
            + '<circle cx="90" cy="70" r="16" fill="#f2c14e"/>'
            + '<path d="M60,220 Q120,200 180,220" stroke="#f7f2e7" '
            'stroke-width="3" fill="none"/>')


SCENES = {
    "blast": blast, "gavel": gavel, "summit": summit, "mine": mine,
    "jet": jet, "missile": missile, "fire": fire, "asteroid": asteroid,
    "storm": storm, "vote": vote, "tree": tree, "stadium": stadium,
    "pitch": pitch,
}
