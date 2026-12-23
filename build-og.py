#!/usr/bin/env python3
"""The link-preview cards, 1200x630, from the same shelf and words: og.png (this site), og-en.png and og-km.png (the coming page).   python3 build-og.py"""
import io, os, runpy, subprocess, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); B = runpy.run_path(os.path.join(HERE, "build-boards.py")); art = B["art"]
THINGS = [("vase", 70, .84), ("book2", 178, .80), ("book", 290, .90), ("gem", 412, .92), ("lamp", 1150, 1.0), ("mug", 590, 1.02), ("phone", 880, 318, 1.16, 7)]
def card(lang, out):
    t = B["mk"](lang); sc = art.scene(1200, 630, 566, THINGS, (560, -60, 1.0)).replace("@ALT@", "").replace('href="codes/1.svg"', 'href="file://%s/codes/1.svg"' % HERE)
    km = lang == "km"
    page = ('<!doctype html><html lang="%s" data-theme="light"><head><meta charset="utf-8"><link rel="stylesheet" href="%s"><style>%shtml,body{width:1200px;height:630px;overflow:hidden}.c{position:relative;width:1200px;height:630px;color:var(--on-wall)}.c .say{position:absolute;left:64px;top:52px;width:%dpx}.c .wordmark{font-size:30px;color:var(--on-wall)}.c .wordmark svg{animation:none;color:#a03f00}.c h1{font-size:%dpx!important;line-height:%s!important;margin-top:22px}</style></head><body><div class="c">%s<div class="say">%s<h1>%s</h1></div></div></body></html>'
            % (lang, B["FONTS"], B["css"](), 640 if km else 560, 38 if km else 62, "1.6" if km else "1.03", sc, B["logo"](), t("title")))
    with tempfile.TemporaryDirectory() as tmp:
        src, png = os.path.join(tmp, "c.html"), os.path.join(HERE, out); io.open(src, "w", encoding="utf-8").write(page)
        subprocess.run([B["CHROME"], "--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files", "--force-device-scale-factor=1", "--window-size=1200,730", "--virtual-time-budget=6000", "--screenshot=" + png, "file://" + src], check=True, capture_output=True, timeout=60)
        subprocess.run(["magick", png, "-crop", "1200x630+0+0", "+repage", "-strip", png], check=True)
    print(out, os.path.getsize(png))
card("en", "og-en.png"); card("km", "og-km.png")
io.open(os.path.join(HERE, "og.png"), "wb").write(io.open(os.path.join(HERE, "og-en.png"), "rb").read())
