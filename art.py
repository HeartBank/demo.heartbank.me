"""The drawings: one shelf, its objects, and the pictures people keep. Colors that change at night are CSS variables (board.base.css)."""
import math
from brand import EMBLEM
INK_ME = "#c95103"                       # what the brand layer's code recipe draws a heartbank.me code in (codes/1.svg)
_n = [0]
def uid(p):
    _n[0] += 1; return "%s%d" % (p, _n[0])
def at(x, y, inner, s=1, r=0, extra=""): return '<g transform="translate(%s %s) rotate(%s) scale(%s)" %s>%s</g>' % (x, y, r, s, extra, inner)
def heart(cx, cy, w, fill, extra=""):
    k = w / 18.0828
    return '<path transform="translate(%.2f %.2f) scale(%.4f) translate(-12.7237 -11.2776)" d="%s" fill="%s" %s/>' % (cx, cy, k, EMBLEM, fill, extra)
def sticker(w):
    """The real code recipe (codes/1.svg, a SAMPLE that opens nothing), cut to the emblem with a white edge."""
    c = uid("st"); k = w / 18.0828; s = 16.632 * k / 1
    # in the code picture the emblem sits at matrix(16.632 0 0 16.632 -51.628 -27.572) of 320
    q = k / 16.632
    return ('<g transform="scale(%.4f) translate(-12.7237 -11.2776)"><path d="%s" fill="#5c1f00" opacity=".22" transform="translate(.25 .5)"/><path d="%s" fill="#fff" stroke="#fff" stroke-width="1.7" stroke-linejoin="round"/>'
            '<clipPath id="%s"><path d="%s"/></clipPath><g clip-path="url(#%s)"><image href="codes/1.svg" x="%.4f" y="%.4f" width="%.4f" height="%.4f"/></g><path d="%s" fill="none" stroke="%s" stroke-width=".7"/></g>'
            % (k, EMBLEM, EMBLEM, c, EMBLEM, c, 51.628/16.632, 27.572/16.632, 320/16.632, 320/16.632, EMBLEM, INK_ME))
def mug(steam=True):
    b = "M-74 -150 L-69 -26 Q-68 0 -42 0 H42 Q68 0 69 -26 L74 -150 Z"; c, g = uid("m"), uid("g")
    s = '<defs><clipPath id="%s"><path d="%s"/></clipPath><linearGradient id="%s"><stop offset="0" stop-color="#fff" stop-opacity=".30"/><stop offset=".28" stop-color="#fff" stop-opacity="0"/><stop offset=".68" stop-color="#062a33" stop-opacity="0"/><stop offset="1" stop-color="#062a33" stop-opacity=".42"/></linearGradient></defs>' % (c, b, g)
    s += '<path d="M-68 -124 C-124 -134 -128 -40 -64 -44" fill="none" stroke="#0c5a66" stroke-width="21" stroke-linecap="round"/><path d="M-68 -124 C-119 -132 -124 -46 -64 -48" fill="none" stroke="#1b8492" stroke-width="10" stroke-linecap="round"/>'
    s += '<path d="%s" fill="#12707d"/><g clip-path="url(#%s)"><path d="M-80 -30 C-50 -46 -30 -22 0 -32 S50 -46 80 -28 V10 H-80Z" fill="#f3e7d3"/><rect x="-80" y="-160" width="160" height="170" fill="url(#%s)"/></g>' % (b, c, g)
    s += '<ellipse cx="0" cy="-150" rx="74" ry="13" fill="#2c97a4"/><ellipse cx="0" cy="-149" rx="65" ry="9.5" fill="#0a434c"/><ellipse cx="2" cy="-146" rx="58" ry="6.4" fill="#4a2413"/>'
    if steam: s += '<g fill="none" stroke="var(--steam)" stroke-width="7" stroke-linecap="round" opacity=".6"><path d="M-18 -172 c-14 -20 14 -30 0 -54"/><path d="M14 -176 c-12 -18 12 -30 2 -48"/></g>'
    return s + at(4, -82, sticker(76), 1, -5)
def gem(R=60, chip=False, hue=((58,4,18),(196,16,46),(255,138,150))):
    """An eight-sided cut stone seen from the front, every face lit from the upper left."""
    P = lambda r, a: (r * math.cos(a), r * math.sin(a) * 1.0)
    def col(t):
        a, b, u = (hue[0], hue[1], t * 2) if t < .5 else (hue[1], hue[2], t * 2 - 1)
        return "rgb(%d,%d,%d)" % tuple(round(p + (q - p) * u) for p, q in zip(a, b))
    n, o = 8, math.pi / 8; out = [P(R, o + i * math.pi / 4) for i in range(n)]; mid = [P(R * .80, i * math.pi / 4 + math.pi / 4) for i in range(n)]; inn = [P(R * .53, o + i * math.pi / 4) for i in range(n)]
    T = lambda pts, c: '<path d="M%s Z" fill="%s" stroke="%s" stroke-width=".6" stroke-linejoin="round"/>' % (" L".join("%.1f %.1f" % p for p in pts), c, c)
    lit = lambda a, w=0: max(0, min(1, .5 + .46 * math.cos(a - math.radians(232)) + w))
    s = ""
    for i in range(n):
        j = (i + 1) % n; a = i * math.pi / 4 + math.pi / 4; b = o + i * math.pi / 4
        s += T([out[i], out[j], mid[i]], col(lit(a, -.12))) + T([mid[i], inn[i], inn[j]], col(lit(a, .10)))
        h = (i - 1) % n; s += T([out[i], mid[i], inn[i]], col(lit(b, .16 if i % 2 else -.14))) + T([out[i], mid[h], inn[i]], col(lit(b, -.05 if i % 2 else .2)))
    g = uid("t"); s += '<defs><linearGradient id="%s" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="%s"/><stop offset=".5" stop-color="%s"/><stop offset="1" stop-color="%s"/></linearGradient></defs>' % (g, col(.86), col(.5), col(.24))
    s += '<path d="M%s Z" fill="url(#%s)"/>' % (" L".join("%.1f %.1f" % p for p in inn), g)
    if chip:
        c = R * .2; s += '<g fill="none" stroke="#ffd9a8" stroke-width="%.2f" opacity=".95" stroke-linejoin="round">' % (R * .012)
        for k in (1.75, 1.45, 1.15): s += '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="%.1f"/>' % (-c*k, -c*k, 2*c*k, 2*c*k, c*.3)
        s += '</g><rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="%.1f" fill="#ffd9a8"/><rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="%.1f" fill="#7d3b12"/>' % (-c*.62, -c*.62, c*1.24, c*1.24, c*.2, -c*.34, -c*.34, c*.68, c*.68, c*.1)
    s += '<path d="M%.1f %.1f L%.1f %.1f L%.1f %.1f L%.1f %.1f Z" fill="#fff" opacity=".5"/>' % (-R*.44, -R*.26, -R*.2, -R*.48, R*.02, -R*.48, -R*.44, -R*.05)
    return s
def gem_on_stand(R=46):
    s = '<path d="M-26 0 H26 L18 -12 H-18Z" fill="#b57a2a"/><path d="M-18 -12 H18 L14 -17 H-14Z" fill="#f0c274"/><path d="M-30 -36 C-22 -18 -12 -15 0 -15 S22 -18 30 -36" fill="none" stroke="#e0a950" stroke-width="5" stroke-linecap="round"/>'
    return s + at(0, -15 - R * .92, gem(R))
def yearbook(h=210, cover="#29347a", dark="#1b2358", foil="#ffc98f"):
    w = h * .70
    s = '<path d="M%s 0 h%s v%s h%s z" fill="#f7ead4"/>' % (-w/2 + 6, w + 5, -h + 7, -(w + 5))
    s += "".join('<path d="M%.1f %.1f v%.1f" stroke="#cdb48f" stroke-width="1"/>' % (w/2 + 2 + i * 3, -2, -h + 12) for i in range(3))
    s += '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="5" fill="%s"/><path d="M%.1f %.1f h%.1f v%.1f h%.1f a5 5 0 0 1 -5 -5 v%.1f a5 5 0 0 1 5 -5z" fill="%s"/>' % (-w/2, -h, w, h, cover, -w/2 + 5, -h, w*.12 - 5, h, -(w*.12 - 5), -h + 10, dark)
    s += '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="3" fill="none" stroke="%s" stroke-width="1.6" opacity=".75"/>' % (-w/2 + w*.20, -h + h*.07, w*.70, h*.86, foil)
    s += heart(w*.05, -h*.57, w*.36, foil) + "".join('<path d="M%.1f %.1f h%.1f" stroke="%s" stroke-width="2.4" stroke-linecap="round"/>' % (w*.05 - q/2, y, q, foil) for q, y in ((w*.36, -h*.27), (w*.22, -h*.225)))
    return s + '<path d="M%.1f 0 v14 l5 -5 l5 5 v-14z" fill="#e4572e"/>' % (w*.22)
def lying(w, h, c, d): return '<path d="M%s 0 h%s v%s h%s a%s %s 0 0 1 0 %sz" fill="%s"/><path d="M%s -4 h%s v%s h%s z" fill="#f7ead4"/><path d="M%s -%s h%s" stroke="#cdb48f" stroke-width="1"/><path d="M%s 0 h12 v%s h-12 z" fill="%s"/>' % (-w/2 + h/2, w - h/2, -h, -(w - h/2), h/2, h/2, h, c, -w/2 + h, w - h + 1, -h + 8, -(w - h + 1), -w/2 + h, h/2, w - h, -w/2 + h*.9, -h, d)
def branch(n=9, L=210, fill="var(--leaf)", stem="var(--stem)", seed=0):
    s = ""
    for k, (bend, ln) in enumerate(((-.42, 1), (.10, 1.12), (.55, .84))):
        pt = lambda t: (bend * L * ln * t * t, -L * ln * t)
        s += '<path d="M0 0 Q0 %.1f %.1f %.1f" fill="none" stroke="%s" stroke-width="4" stroke-linecap="round"/>' % (-L*ln*.5, *pt(1), stem)
        for i in range(2, n + 1):
            t = i / n; x, y = pt(t); a = math.degrees(math.atan2(-1, 2 * bend * t)); side = 1 if i % 2 else -1; q = 44 - 14 * t
            s += '<path transform="translate(%.1f %.1f) rotate(%.1f)" d="M0 0 C%.1f %.1f %.1f %.1f %.1f 0 C%.1f %.1f %.1f %.1f 0 0Z" fill="%s" opacity="%s"/>' % (x, y, a + side * 48 if i < n else a, q*.3, -q*.34, q*.75, -q*.3, q, q*.75, q*.2, q*.3, q*.24, fill, 1 if side > 0 else .82)
    return s
def vase(): return at(0, -92, branch()) + '<path d="M-15 -104 h30 c-2 22 25 34 25 66 c0 26 -14 38 -26 38 h-28 c-12 0 -26 -12 -26 -38 c0 -32 27 -44 25 -66z" fill="#f6e4c8"/><path d="M8 -104 h7 c-2 22 25 34 25 66 c0 26 -14 38 -26 38 h-10 c22 -10 26 -52 4 -104z" fill="#d9b98d"/><ellipse cx="0" cy="-104" rx="15" ry="3.6" fill="#a9835a"/><path d="M-39 -46 q39 14 78 0" fill="none" stroke="#e4572e" stroke-width="5"/>'
def lamp(): return '<rect x="-5" y="-96" width="10" height="90" fill="#8d5a2c"/><path d="M-32 0 h64 q-2 -12 -20 -12 h-24 q-18 0 -20 12z" fill="#b57a2a"/><path d="M-66 -92 C-66 -150 66 -150 66 -92 C66 -84 -66 -84 -66 -92Z" fill="var(--shade)"/><path d="M-66 -92 C-66 -84 66 -84 66 -92 C66 -98 -66 -98 -66 -92Z" fill="var(--shade2)"/>'

# ---------------------------------------------------------------- people (drawn, made up)
SK, SK2 = "#b9794f", "#a1643e"
HA, HA2 = "#e3ad82", "#c98d61"        # the hand that holds the phone: another person
def grandma():
    """174 x 376: a grandmother in a garden, waving. A checked krama round her neck."""
    c, k = uid("gc"), uid("kr")
    s = '<defs><clipPath id="%s"><rect width="174" height="376"/></clipPath><pattern id="%s" width="12" height="12" patternUnits="userSpaceOnUse" patternTransform="rotate(18)"><rect width="12" height="12" fill="#fff"/><path d="M0 3h12M3 0v12" stroke="#d3302f" stroke-width="5" opacity=".72"/></pattern></defs><g clip-path="url(#%s)">' % (c, k, c)
    s += '<rect width="174" height="376" fill="#bfe6ea"/><circle cx="128" cy="62" r="27" fill="#fff2c2"/><path d="M0 172 C40 138 90 150 174 128 V376 H0Z" fill="#8cc38a"/><path d="M0 214 C50 190 110 206 174 182 V376 H0Z" fill="#5fa56a"/>'
    for x, y, r, q in ((-6, 226, -62, 130), (-10, 236, -34, 120), (4, 250, -84, 110), (182, 250, -128, 110), (184, 268, -152, 96)):
        s += '<g transform="translate(%d %d) rotate(%d)"><path d="M0 0 C%d -24 %d -20 %d 0 C%d 14 %d 20 0 0Z" fill="#2f7a4d"/><path d="M4 0 H%d" stroke="#7dbb7b" stroke-width="2"/></g>' % (x, y, r, q*.3, q*.8, q, q*.8, q*.3, q - 8)
    s += '<g transform="translate(-13 -40) scale(1.11)"><circle cx="66" cy="137" r="20" fill="#e9e5ec"/><path d="M50 133 q16 -12 32 0" stroke="#c4bdcb" stroke-width="2.5" fill="none"/>'
    s += '<path d="M112 318 C142 304 146 262 147 226" fill="none" stroke="#fff6e8" stroke-width="32" stroke-linecap="round"/><path d="M147 246 V206" stroke="%s" stroke-width="19" stroke-linecap="round"/>' % SK
    s += "".join('<path d="M%s %s L%s %s" stroke="%s" stroke-width="7.6" stroke-linecap="round"/>' % (*p, SK) for p in ((140, 192, 132, 170), (145, 188, 142, 162), (151, 188, 152, 162), (156, 192, 162, 168), (137, 202, 126, 194)))
    s += '<ellipse cx="147.500" cy="198" rx="12.500" ry="14" fill="%s"/>' % SK
    s += '<path d="M-14 376 C-14 304 14 286 46 278 H92 C124 286 136 308 138 376Z" fill="#fff6e8"/><path d="M52 236 h30 v40 c0 14 -30 14 -30 0z" fill="%s"/>' % SK2
    s += '<path d="M26 292 C30 264 48 268 67 276 C86 268 104 262 110 290 C94 312 42 314 26 292Z" fill="url(#%s)"/><path d="M58 298 l-12 74 h27 l3 -72z" fill="url(#%s)"/><path d="M46 372h27" stroke="#d3302f" stroke-width="3"/>' % (k, k)
    s += '<circle cx="24" cy="202" r="9" fill="%s"/><circle cx="110" cy="202" r="9" fill="%s"/><path d="M25 190 C25 146 109 146 109 190 C109 232 92 252 67 252 S25 232 25 190Z" fill="%s"/>' % (SK2, SK2, SK)
    s += '<path d="M22 196 C14 134 120 134 112 196 C106 170 92 160 67 160 S28 170 22 196Z" fill="#e9e5ec"/><path d="M38 162 q28 -20 58 0" stroke="#c4bdcb" stroke-width="2.5" fill="none"/>'
    s += '<g fill="none" stroke="#4a2413" stroke-width="3.6" stroke-linecap="round"><path d="M41 199 q8 -8 16 0M77 199 q8 -8 16 0"/><path d="M40 186 q9 -5 17 -1M77 185 q9 -4 17 1" stroke="#bdb5c2" stroke-width="3"/><path d="M64 205 q-4 9 4 9" stroke="%s" stroke-width="3"/></g>' % SK2
    s += '<path d="M48 220 q19 22 38 0 q-19 6 -38 0z" fill="#fff"/><path d="M48 220 q19 22 38 0" fill="none" stroke="#7c2f22" stroke-width="3" stroke-linecap="round"/><g fill="#e4735a" opacity=".5"><circle cx="38" cy="214" r="7.500"/><circle cx="96" cy="214" r="7.500"/></g><g stroke="%s" stroke-width="2" stroke-linecap="round"><path d="M30 199l-3 -3M30 203h-4M104 199l3 -3M104 203h4"/></g>' % SK2
    s += '<g fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round"><path d="M168 176 q5 10 2 20M118 168 q-3 7 -2 13"/></g></g>'
    return s + "</g>"
def phone(hand=True):
    """190 x 392, centered. A hand holds it from the right."""
    c = uid("ph"); s = ""
    if hand:
        s += '<path d="M40 60 C120 70 120 130 150 190 L250 420 H70 C70 330 20 260 10 180Z" fill="%s"/>' % HA2
    s += '<rect x="-95" y="-196" width="190" height="392" rx="36" fill="#15131b"/><rect x="-93" y="-194" width="186" height="388" rx="34" fill="none" stroke="#5c5668" stroke-width="2"/><defs><clipPath id="%s"><rect x="-87" y="-188" width="174" height="376" rx="28"/></clipPath></defs><g clip-path="url(#%s)">%s</g><rect x="-26" y="-178" width="52" height="14" rx="7" fill="#15131b"/>' % (c, c, at(-87, -188, grandma()))
    s += '<path d="M-86 -100 L40 -188 H-60 Q-87 -188 -87 -160Z" fill="#fff" opacity=".10"/>'
    if hand:
        s += "".join('<rect x="-111" y="%d" width="40" height="29" rx="14.500" fill="%s"/><path d="M-80 %d q6 6 0 12" stroke="%s" stroke-width="2" fill="none"/>' % (y, HA, y + 8, HA2) for y in (24, 57, 90, 122))
        s += '<path d="M150 210 C158 160 134 112 94 88 C76 76 58 88 68 106 C82 130 88 150 88 176 L112 226Z" fill="%s"/><path d="M68 104 c-3 -13 10 -20 20 -14 c-2 11 -9 18 -20 14z" fill="#f8d6b8"/>' % HA
        s += '<path d="M94 196 L160 176 C190 250 226 330 262 420 H92 C104 340 104 260 94 196Z" fill="%s"/><path d="M92 268 L206 240 C230 290 250 350 280 430 H84 C96 380 98 320 92 268Z" fill="#fbf3e6"/><path d="M92 268 L206 240 l7 17 L92 288z" fill="#e0cdb0"/>' % HA
    return s

# ---------------------------------------------------------------- the shelf
def scene(w, h, shelf, things, win, cls=""):
    """The wall, its light, the shelf at y=shelf, then the things in order. win = (x, y, scale) of the window's light."""
    b, g, v, q = uid("bl"), uid("lg"), uid("wl"), uid("pn"); wx, wy, ws = win
    s = '<svg class="scene %s" viewBox="0 0 %d %d" preserveAspectRatio="xMidYMax slice" role="img" aria-label="@ALT@">' % (cls, w, h)
    s += '<defs><filter id="%s" x="-20%%" y="-20%%" width="140%%" height="140%%"><feGaussianBlur stdDeviation="7"/></filter><radialGradient id="%s"><stop offset="0" stop-color="#ffb45e" stop-opacity=".95"/><stop offset=".35" stop-color="#ff8f3c" stop-opacity=".45"/><stop offset="1" stop-color="#ff7a2a" stop-opacity="0"/></radialGradient><linearGradient id="%s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--wall1)"/><stop offset="1" stop-color="var(--wall2)"/></linearGradient></defs>' % (b, g, v)
    s += '<rect width="%d" height="%d" fill="url(#%s)"/>' % (w, h, v)
    pane = "".join('<path d="M%d %d h128 v150 h-128z"/>' % (x, y) for x in (0, 142) for y in (0, 164, 328))
    tr = 'transform="translate(%s %s) scale(%s) skewX(-24) skewY(7)"' % (wx, wy, ws)
    s += '<clipPath id="%s">%s</clipPath><g %s fill="var(--sun)">%s</g><g clip-path="url(#%s)"><g filter="url(#%s)" opacity=".55">%s</g></g>' % (q, pane.replace("/>", " " + tr + "/>"), tr, pane, q, b, at(wx + 60 * ws, wy + 470 * ws, branch(9, 330, "var(--shadow)", "var(--shadow)"), ws, 8))
    lampx = [t for t in things if t[0] == "lamp"]
    if lampx: _, x, sc = lampx[0]; s += '<circle class="glow" cx="%s" cy="%s" r="%s" fill="url(#%s)"/>' % (x, shelf - 100 * sc, 520 * sc, g)
    s += '<rect y="%d" width="%d" height="%d" fill="var(--under)"/><rect y="%d" width="%d" height="30" fill="var(--under2)"/><rect y="%d" width="%d" height="26" fill="var(--wood)"/><rect y="%d" width="%d" height="8" fill="var(--wood2)"/>' % (shelf + 20, w, h, shelf + 20, w, shelf - 4, w, shelf - 4, w)
    draw = {"mug": mug, "gem": gem_on_stand, "book": yearbook, "vase": vase, "lamp": lamp}; front = ""
    for t in things:
        k, x, sc = t[:3]
        if k == "phone": front += at(x, t[2], phone(), t[3], t[4]); continue
        y = t[3] if len(t) > 3 else shelf
        if k == "ledge": s += '<path d="M0 %d h%d v26 a10 10 0 0 1 -10 10 h%d z" fill="var(--shadow)" opacity=".4"/><rect x="-10" y="%d" width="%d" height="22" rx="4" fill="var(--wood)"/><rect x="-10" y="%d" width="%d" height="7" rx="3" fill="var(--wood2)"/>' % (y + 10, x, -(x - 10), y - 2, x + 10, y - 2, x + 10); continue
        half = {"mug": 78, "gem": 34, "book": 78, "vase": 40, "lamp": 38, "stack": 96, "book2": 70, "book3": 60}[k] * sc
        s += '<ellipse cx="%.1f" cy="%d" rx="%.1f" ry="6" fill="var(--shadow)" opacity=".5"/>' % (x + 10 * sc, y, half * 1.12)
        if k == "stack": s += at(x, shelf, lying(190, 34, "#e4572e", "#b93d18") + at(-6, -34, lying(166, 28, "#f2b33d", "#c98a17")) + at(4, -62, gem_on_stand()), sc)
        elif k == "book2": s += at(x, shelf, yearbook(196, "#12707d", "#0b4d57"), sc)
        elif k == "book3": s += at(x, shelf, yearbook(178, "#8b2f4d", "#641d35"), sc)
        else: s += at(x, y, draw[k](), sc)
    return s + front + "</svg>"

# ---------------------------------------------------------------- close-ups
def big_mug(w=700, h=360):
    return '<svg viewBox="0 0 %d %d" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><defs><clipPath id="bm%d"><rect width="%d" height="%d"/></clipPath></defs><g clip-path="url(#bm%d)"><g fill="var(--sun)" transform="translate(40 -60) skewX(-24)"><path d="M120 0h150v600h-150zM300 0h150v600h-150z"/></g>%s</g></svg>' % (w, h, w, w, h, w, at(w * .54, h + 60, mug(False), 2.5, -3))
def big_gem(w=510, h=250):
    f, k = uid("rf"), uid("rm")
    rays = "".join('<path d="M0 0 L%.1f %.1f L%.1f %.1f Z" fill="#ff8a96" opacity=".10"/>' % (420*math.cos(a), 420*math.sin(a), 420*math.cos(a+.13), 420*math.sin(a+.13)) for a in [i * math.pi / 9 for i in range(18)])
    return '<svg viewBox="0 0 %d %d" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><defs><radialGradient id="%s" gradientUnits="userSpaceOnUse" cx="0" cy="0" r="%d"><stop offset=".45" stop-color="#fff"/><stop offset="1" stop-color="#000"/></radialGradient><mask id="%s" maskUnits="userSpaceOnUse" x="-420" y="-420" width="840" height="840"><circle r="420" fill="url(#%s)"/></mask></defs>%s</svg>' % (w, h, f, h / 2, k, f, at(w/2, h/2, '<g mask="url(#%s)">%s</g>' % (k, rays) + gem(92, True)))
def big_book(w=510, h=250):
    slip = lambda x, r, c: '<g transform="translate(%d -196) rotate(%d)"><rect x="-26" y="-34" width="52" height="60" rx="4" fill="%s"/>%s<path d="M-14 -4h28M-14 5h18" stroke="#29347a" stroke-width="3" stroke-linecap="round" opacity=".6"/></g>' % (x, r, c, heart(0, -19, 13, "#e4572e"))
    return '<svg viewBox="0 0 %d %d" preserveAspectRatio="xMidYMax slice" aria-hidden="true"><ellipse cx="%d" cy="%d" rx="130" ry="9" fill="#0b3a52" opacity=".25"/>%s</svg>' % (w, h, w/2, h - 14, at(w/2, h - 16, slip(-34, -12, "#fff") + slip(12, 5, "#ffe2b8") + slip(50, 15, "#fff") + yearbook(196), .92, -4))

# ---------------------------------------------------------------- the pictures in the gallery
def tile(kind):
    v = lambda inner, bg, w=200, h=200: '<svg viewBox="0 0 %d %d" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><rect width="%d" height="%d" fill="%s"/>%s</svg>' % (w, h, w, h, bg, inner)
    if kind == "grandma": return '<svg viewBox="0 70 174 250" preserveAspectRatio="xMidYMid slice" aria-hidden="true">%s</svg>' % grandma()
    if kind == "river": return v('<circle cx="140" cy="66" r="24" fill="#ffe9ad"/><path d="M0 104 C50 84 90 98 200 80 V200 H0Z" fill="#4c7a6d"/><path d="M0 122 H200 V200 H0Z" fill="#f79a5b"/><g stroke="#ffd29a" stroke-width="4" stroke-linecap="round"><path d="M118 132h44M126 144h28M20 160h40M100 178h60"/></g><path d="M34 140 q42 22 92 0 q-12 22 -46 22 t-46 -22z" fill="#5a2413"/><circle cx="84" cy="112" r="8" fill="#7a4b32"/><path d="M72 144 c0 -18 5 -24 12 -24 s12 6 12 24z" fill="#fff"/><path d="M70 108 q14 -14 28 0z" fill="#f2d38a"/><path d="M100 96 L112 156" stroke="#5a2413" stroke-width="3"/>', "#ffc27d")
    if kind == "voice":
        hs = [.25,.5,.8,.45,.95,.6,.3,.7,1,.55,.35,.75,.5,.85,.4,.25]
        return v("".join('<rect x="%d" y="%.1f" width="7" height="%.1f" rx="3.500" fill="#fff"/>' % (22 + i * 10, 100 - 56 * q, 112 * q) for i, q in enumerate(hs)), "#c74a00")
    if kind == "noodles": return v('<path d="M0 0h200v200H0z" fill="#2c6e63"/><circle cx="100" cy="104" r="78" fill="#1d4d46"/><circle cx="100" cy="100" r="76" fill="#fff"/><circle cx="100" cy="100" r="62" fill="#e9a03f"/><g fill="none" stroke="#fbe7b2" stroke-width="7" stroke-linecap="round"><path d="M58 92 c20 -24 44 14 70 -10M62 112 c24 -20 40 18 74 -6M72 130 c20 -14 36 10 56 -4"/></g><g fill="#3f9a4e"><ellipse cx="78" cy="78" rx="13" ry="6" transform="rotate(-24 78 78)"/><ellipse cx="124" cy="122" rx="13" ry="6" transform="rotate(30 124 122)"/></g><circle cx="126" cy="80" r="17" fill="#fff"/><circle cx="126" cy="80" r="8.500" fill="#f6a51f"/><path d="M150 -6 L112 92M170 2 L122 98" stroke="#7a3b16" stroke-width="6" stroke-linecap="round"/>', "#2c6e63")
    if kind == "letter": return v('<g transform="rotate(-7 100 100)"><rect x="38" y="30" width="124" height="146" rx="6" fill="#fffaf0"/>%s<g stroke="#5b3a86" stroke-width="5" stroke-linecap="round" opacity=".75"><path d="M56 94h86M56 112h74M56 130h84M56 148h44"/></g></g>' % heart(72, 62, 26, "#e4572e"), "#9b7fd0")
    if kind == "kids": return v('<circle cx="46" cy="44" r="20" fill="#fff3c4"/><path d="M0 128 C50 108 120 122 200 104 V200 H0Z" fill="#79b86f"/><path d="M150 26 l26 14 -16 26 -26 -14z" fill="#e4572e"/><path d="M147 52 C136 86 122 92 100 112" fill="none" stroke="#fff" stroke-width="2.500"/><path d="M144 52 q-10 6 -6 14 q-9 4 -4 14" fill="none" stroke="#e4572e" stroke-width="4"/><circle cx="84" cy="98" r="14" fill="#8a5a3c"/><path d="M70 97 c-2 -22 30 -22 28 0 q-14 -12 -28 0z" fill="#231712"/><path d="M66 160 c0 -32 6 -46 18 -46 s18 14 18 46z" fill="#f2b33d"/><path d="M92 122 L104 108" stroke="#8a5a3c" stroke-width="8" stroke-linecap="round"/><path d="M76 160v24M92 160v24" stroke="#8a5a3c" stroke-width="8" stroke-linecap="round"/><circle cx="44" cy="116" r="12" fill="#a66b45"/><path d="M32 115 c-2 -19 26 -19 24 0 q-12 -10 -24 0z" fill="#231712"/><path d="M28 170 c0 -28 6 -40 16 -40 s16 12 16 40z" fill="#fff"/><path d="M38 170v18M50 170v18" stroke="#a66b45" stroke-width="7" stroke-linecap="round"/>', "#9fd6ea")
    if kind == "flowers":
        fl = lambda x, y, r, c, d: "".join('<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" transform="rotate(%d %.1f %.1f)" fill="%s"/>' % (x + r*.62*math.cos(a), y + r*.62*math.sin(a), r*.5, r*.3, math.degrees(a), x + r*.62*math.cos(a), y + r*.62*math.sin(a), c) for a in [i*math.pi/4 for i in range(8)]) + '<circle cx="%d" cy="%d" r="%.1f" fill="%s"/>' % (x, y, r*.34, d)
        return v('<g stroke="#2f7a4d" stroke-width="6" stroke-linecap="round" fill="none"><path d="M100 180 C96 140 70 120 62 84M100 180 C100 140 102 100 104 62M100 180 C106 140 132 122 144 92"/></g><path d="M78 132h44l-8 62h-28z" fill="#fff"/><path d="M80 146h40l-1.500 12h-37z" fill="#12707d"/>' + fl(60, 78, 32, "#fff", "#f2b33d") + fl(106, 52, 36, "#ffd36b", "#b95a12") + fl(148, 88, 30, "#ff8f7a", "#8b2f4d"), "#f7cfd6")
    if kind == "dog": return v('<path d="M0 150h200v50H0z" fill="#d99a4e"/><path d="M52 200 c-4 -52 12 -76 48 -76 s52 24 48 76z" fill="#c98144"/><path d="M80 200 c0 -34 6 -48 20 -48 s20 14 20 48z" fill="#fbeedb"/><path d="M58 62 L48 22 Q70 22 82 46z M142 62 L152 22 Q130 22 118 46z" fill="#a4602c"/><path d="M52 86 C52 30 148 30 148 86 C148 124 126 142 100 142 S52 124 52 86Z" fill="#c98144"/><path d="M74 108 C74 84 90 80 100 80 S126 84 126 108 C126 130 114 138 100 138 S74 130 74 108Z" fill="#fbeedb"/><circle cx="78" cy="78" r="6.500" fill="#2a160c"/><circle cx="122" cy="78" r="6.500" fill="#2a160c"/><path d="M90 94 h20 q0 13 -10 13 t-10 -13z" fill="#2a160c"/><path d="M100 107 v6 M86 113 q14 12 28 0" fill="none" stroke="#2a160c" stroke-width="3.500" stroke-linecap="round"/><path d="M94 119 h13 v9 q-6.500 8 -13 0z" fill="#e8707a"/><path d="M62 138 q38 20 76 0" stroke="#e4572e" stroke-width="8" fill="none" stroke-linecap="round"/>', "#a9dccb")
    if kind == "baby": return v('<path d="M0 0h200v200H0z" fill="#f6b7a0"/><path d="M10 200 c0 -70 40 -88 90 -88 s90 18 90 88z" fill="#fff"/><path d="M32 200 c6 -50 34 -66 68 -66 s62 16 68 66z" fill="#cfe7ee"/><circle cx="100" cy="92" r="42" fill="#c98a62"/><path d="M80 54 q22 -18 36 4 q-16 -4 -36 -4z" fill="#3a2418"/><g fill="none" stroke="#4a2413" stroke-width="3.600" stroke-linecap="round"><path d="M76 94 q8 7 16 0M108 94 q8 7 16 0M92 112 q8 6 16 0"/></g><g fill="#e4735a" opacity=".45"><circle cx="72" cy="106" r="8"/><circle cx="128" cy="106" r="8"/></g>', "#f6b7a0")
def spot(kind):
    P = lambda x, y, s, top, hair, skin: at(x, y, '<path d="M-24 34 C-24 10 -13 4 0 4 S24 10 24 34Z" fill="%s"/><circle cy="-10" r="14" fill="%s"/><path d="M-14 -11 C-15 -29 15 -29 14 -11 C8 -18 -8 -18 -14 -11Z" fill="%s"/>' % (top, skin, hair), s)
    if kind == "treasury": inner = P(36, 58, 1, "#12707d", "#2a1d17", "#b9794f") + P(108, 60, .86, "#e4572e", "#e9e5ec", "#c98a62") + heart(72, 34, 19, "var(--accent)")
    else: inner = '<rect x="34" y="16" width="76" height="60" rx="8" fill="#fff"/><rect x="40" y="22" width="64" height="36" rx="4" fill="#9fd6ea"/><path d="M40 58 l20 -20 14 12 10 -8 20 16z" fill="#5fa56a"/><path d="M46 68 c8 -8 10 6 18 -1 s10 4 18 -1" fill="none" stroke="var(--accent)" stroke-width="3" stroke-linecap="round"/><path d="M86 66 l28 -30 8 7 -28 30 -10 3z" fill="#29347a"/>'
    return '<svg class="spot" viewBox="0 0 144 92" aria-hidden="true"><rect width="144" height="92" rx="16" fill="var(--wash)"/>%s</svg>' % inner
