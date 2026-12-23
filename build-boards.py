#!/usr/bin/env python3
"""Draw every board (English, Khmer, dark) and canvas.json, then measure each one. Never hand-edit the output.   python3 build-boards.py"""
import functools, hashlib, http.server, io, json, os, re, subprocess, sys, threading
from brand import EMBLEM, tok
from words import W
import art

HERE = os.path.dirname(os.path.abspath(__file__))
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
ACCENT, ACCENT_D = art.INK_ME, "#ff9a4d"      # the orange of a heartbank.me code; lifted for a dark ground
FONTS = "https://fonts.googleapis.com/css2?family=Newsreader:opsz,wght@6..72,600&family=IBM+Plex+Sans:wght@400;500;600&family=Noto+Sans+Khmer:wght@400;600&display=swap"
# This surface's own colors, in one place: the wall, the wood and the cards, by day and by night.
DAY = {"wall1": "#ffc59b", "wall2": "#ff9d66", "sun": "rgba(255,241,205,.62)", "shadow": "rgba(120,44,8,.50)", "steam": "#fff", "wood": "#8a3f1c", "wood2": "#b45a2b", "under": "#f08a52", "under2": "rgba(90,28,4,.30)",
       "leaf": "#2f7a4d", "stem": "#5b6b2e", "shade": "#fff1d8", "shade2": "#e9c79a", "on-wall": "#2b1206", "glow": "none", "suno": "1",
       "mo": "#ffe1c7", "mo-t": "#3a1a08", "mo-n": "#a03f00", "ge": "#2c0a1c", "ye": "#c4e6ee", "ye-t": "#0d2b3a", "ye-n": "#1b4f86", "gal": "#211a4d", "accent-text": "#a94300"}
NIGHT = {"wall1": "#1d1738", "wall2": "#3a1f45", "sun": "rgba(150,170,255,.10)", "shadow": "rgba(6,3,18,.62)", "steam": "#ffd7ad", "wood": "#5a2a1c", "wood2": "#a8562c", "under": "#1a1230", "under2": "rgba(0,0,0,.42)",
         "leaf": "#3d7f63", "stem": "#5d6b45", "shade": "#ffe3ae", "shade2": "#ffc46b", "on-wall": "#fff3e6", "glow": "inline", "suno": "1",
         "mo": "#3a1c10", "mo-t": "#ffeadb", "mo-n": "#ffab70", "ge": "#25081a", "ye": "#12303f", "ye-t": "#e2f4f9", "ye-n": "#8ccbe8", "gal": "#1a1440", "accent-text": ACCENT_D}

def css():
    g = lambda p: ";".join("--%s:%s" % (k, tok("%s-%s" % (p, k))) for k in ("bg", "surface", "surface-2", "line", "line-strong", "ink", "ink-dim", "ink-faint"))
    v = lambda d: ";".join("--%s:%s" % kv for kv in d.items())
    root = (':root{%s;%s;--accent:%s;--wash:color-mix(in oklab,%s 12%%,%s);--beat-duration:%s;--beat-delay:%s;--font-display:"Newsreader",Georgia,serif;--font-text:"IBM Plex Sans",system-ui,sans-serif;--font-khmer:"Noto Sans Khmer","Khmer Sangam MN",sans-serif;color-scheme:light}\n'
            '[data-theme=dark]{%s;%s;--accent:%s;--wash:color-mix(in oklab,%s 16%%,%s);color-scheme:dark}\n.glow{display:var(--glow)}\n'
            % (g("l"), v(DAY), ACCENT, ACCENT, tok("l-bg"), tok("beat-duration"), tok("beat-delay"), g("d"), v(NIGHT), ACCENT_D, ACCENT_D, tok("d-bg")))
    return root + io.open(os.path.join(HERE, "brand", "motion.css"), encoding="utf-8").read() + io.open(os.path.join(HERE, "board.base.css"), encoding="utf-8").read()

def mk(lang):
    i = 1 if lang == "km" else 0
    def t(k): return W[k][i]
    t.lang = lang; return t
def ico(d, s=22): return '<svg width="%d" height="%d" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="%s"/></svg>' % (s, s, d)
SHARE, ARROW = "M12 3v12M7 8l5-5 5 5M5 13v6a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2v-6", "M7 17L17 7M8 7h9v9"
def logo(): return '<span class="wordmark" role="img" aria-label="HeartBank®">Heart<svg class="beating" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="%s"/></svg>ank<sup>®</sup></span>' % EMBLEM
def head(t):
    return '<header>%s<span class="tools"><span class="seg"><span%s>EN</span><span lang="km"%s>ខ្មែរ</span></span><span class="ic" role="img" aria-label="%s">%s</span></span></header>' % (logo(), ' class="on"' if t.lang == "en" else "", ' class="on"' if t.lang == "km" else "", t("share"), ico(SHARE))
WIDE = dict(w=1240, h=716, shelf=628, win=(560, -40, 1.12), things=[("vase", 84, 1.0), ("book3", 196, .92), ("book2", 310, .96), ("book", 432, 1.04), ("gem", 572, 1.05), ("lamp", 1176, 1.15), ("mug", 776, 1.14), ("phone", 1008, 366, 1.24, 7)])
NARROW = dict(w=366, h=748, shelf=690, win=(120, 200, .86), things=[("lamp", 306, .62), ("ledge", 150, 1, 446), ("gem", 62, .98, 444), ("book", 74, .96), ("mug", 128, .80), ("phone", 268, 508, .82, 6)])
def hero(t, wide):
    c = dict(WIDE if wide else NARROW)
    return '<section class="hero">%s<div class="say"><h1>%s</h1><p class="lede">%s</p></div></section>' % (art.scene(c["w"], c["h"], c["shelf"], c["things"], c["win"]).replace("@ALT@", t("alt")), t("title"), t("lede"))
def card(t, k, cls, pic): return '<section class="card %s"><div class="pic">%s</div><div class="t"><p class="name">%s</p><h2>%s</h2><p>%s</p></div></section>' % (cls, pic, t(k + "_n"), t(k + "_h"), t(k + "_p"))
def gallery(t, wide):
    order = [("voice", ""), ("grandma", "tall"), ("flowers", ""), ("baby", ""), ("dog", ""), ("kids", "broad"), ("letter", ""), ("noodles", ""), ("river", "broad")]
    if wide: order = [("kids", "broad"), ("voice", ""), ("flowers", ""), ("letter", ""), ("grandma", "tall"), ("baby", ""), ("dog", ""), ("noodles", ""), ("river", "broad")]
    wall = "".join('<div class="%s">%s</div>' % (c, art.tile(re.sub(r"\d", "", k))) for k, c in order)
    return '<section class="card ga"><div class="t"><h2>%s</h2><p>%s</p></div><div class="wall">%s</div></section>' % (t("ga_h"), t("ga_p"), wall)
def today(t):
    go = lambda s, a, b="": '<div class="go">%s<span><b>%s</b>%s</span><span class="ar">%s</span></div>' % (art.spot(s), a, "<i>%s</i>" % b if b else "", ico(ARROW))
    return '<section class="today"><h2>%s</h2>%s%s</section>' % (t("to_h"), go("treasury", t("tr_h"), t("tr_p")), go("sign", t("si_h")))
def foot(t):
    d = '<p class="kmd">%s</p>' % t("draft") if t.lang == "km" else ""
    return ('<footer><p><span class="nw">%s</span> %s</p><p>%s</p>%s<div class="r"><span>%s</span><span>%s</span><span class="seg" style="color:var(--ink-dim)"><span class="on">%s</span><span>%s</span><span>%s</span></span></div></footer>'
            % (t("disc1"), t("disc2"), t("count"), d, t("founder"), t("ceo"), t("auto"), t("light"), t("dark")))
def page(t, wide):
    return ('<div class="app">%s<main>%s<div class="grid">%s%s%s</div>%s%s</main>%s</div>'
            % (head(t), hero(t, wide), card(t, "mo", "mo", art.big_mug(700, 440 if wide else 360)), card(t, "ge", "ge", art.big_gem()), card(t, "ye", "ye", art.big_book()), gallery(t, wide), today(t), foot(t)))

BOARDS = [("Phone", "On a phone", 390, "en", "light"), ("PhoneKm", "On a phone (Khmer)", 390, "km", "light"), ("PhoneDark", "On a phone, at night", 390, "en", "dark"),
          ("Wide", "On a computer", 1280, "en", "light"), ("WideKm", "On a computer (Khmer)", 1280, "km", "light"), ("WideDark", "On a computer, at night", 1280, "en", "dark")]
def html(title, w, lang, theme):
    robots = "".join('<meta name="%s" content="noindex,nofollow">\n' % c for c in ("googlebot", "bingbot", "slurp", "yandex"))
    return ('<!doctype html>\n<html lang="%s" data-theme="%s"%s>\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=%d">\n%s<title>%s</title>\n<link rel="icon" type="image/svg+xml" href="favicon.svg">\n<link rel="stylesheet" href="%s">\n<link rel="stylesheet" href="board.css?v=%s">\n</head>\n<body>%s</body>\n</html>\n'
            % (lang, theme, ' class="wide"' if w == 1280 else "", w, robots, title, FONTS.replace("&", "&amp;"), hashlib.sha256(css().encode()).hexdigest()[:8], page(mk(lang), w == 1280)))

MEASURE = io.open(os.path.join(HERE, "measure.html"), encoding="utf-8").read()
class Q(http.server.SimpleHTTPRequestHandler):
    files = []
    def log_message(self, *a): pass
    def do_GET(self):
        if self.path == "/__m": b = MEASURE.replace("@F@", json.dumps(self.files)).encode(); self.send_response(200); self.send_header("Content-Type", "text/html; charset=utf-8"); self.end_headers(); self.wfile.write(b)
        else: super().do_GET()
def serve():
    s = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Q, directory=HERE)); threading.Thread(target=s.serve_forever, daemon=True).start(); return s
def measure(files):
    Q.files = files; s = serve()
    for budget in (15000, 40000):
        d = subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--virtual-time-budget=%d" % budget, "--dump-dom", "http://127.0.0.1:%d/__m" % s.server_port], capture_output=True, text=True, timeout=60).stdout
        m = re.search(r'<pre id="r">(.*?)</pre>', d, re.S)
        if m: break
    s.shutdown()
    if not m: raise SystemExit("measuring failed: " + d[-300:])
    return json.loads(m.group(1).replace("&lt;", "<").replace("&gt;", ">").replace("&amp;", "&"))

def main():
    io.open(os.path.join(HERE, "board.css"), "w", encoding="utf-8").write(css())
    for f, title, w, lang, theme in BOARDS: io.open(os.path.join(HERE, f + ".html"), "w", encoding="utf-8").write(html(title, w, lang, theme))
    m = measure([(f + ".html", w) for f, _, w, _, _ in BOARDS]); out, x, bad = [], 0, 0
    for f, title, w, *_ in BOARDS:
        h, faults = m[f + ".html"]; bad += bool(faults)
        if faults: print("  ⚠", f, faults[:6])
        out.append(dict(file=f + ".html", title=title, x=x, y=0, w=w, h=h, page="me")); x += w + 90
    json.dump({"pages": [{"id": "me", "name": "heartbank.me"}], "artboards": out}, io.open(os.path.join(HERE, "canvas.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("%d boards drawn, %d with a layout fault · heights %s" % (len(out), bad, [b["h"] for b in out]))
if __name__ == "__main__": main()
