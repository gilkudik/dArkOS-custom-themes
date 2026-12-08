#!/usr/bin/env python3
"""Build the dArkOS (EmulationStation-fcamod) ports of Art Book Next.

usage: build.py [--upstream DIR]
Needs: git, python3, `pip install fonttools`.
Output: dist/es-theme-art-book-next-es/ and dist/es-theme-art-book-next-es-noir/ (+ .zip each).
"""
import argparse, os, shutil, subprocess, sys
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

HERE = os.path.dirname(os.path.abspath(__file__))
UPSTREAM_URL = "https://github.com/anthonycaccese/art-book-next-es.git"

# variant -> upstream artwork folder
VARIANTS = {
    "es-theme-art-book-next-es": "artwork-default",
    "es-theme-art-book-next-es-noir": "artwork-noir",
}
# dArkOS system theme names that differ from the upstream file names
ALIAS = {"cdimono1": "cdi", "mame2003": "mame", "pcenginecd": "pce-cd", "snes-hacks": "snesh",
         "vmac": "macintosh", "atarixegs": "atari800", "msumd": "msu-md", "vmu": "dreamcast"}


def lines(name):
    with open(os.path.join(HERE, name), encoding="utf-8") as f:
        return [l.strip() for l in f if l.strip() and not l.startswith("#")]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--upstream", default=os.path.join(HERE, "upstream"))
    src = ap.parse_args().upstream
    if not os.path.isdir(src):
        subprocess.run(["git", "clone", "--depth", "1", UPSTREAM_URL, src], check=True)

    systems = lines("systems.txt")
    fullnames = dict(l.split("|", 1) for l in lines("fullnames.txt"))
    logos_dir = os.path.join(src, "_inc/systems/logos")

    font = TTFont(os.path.join(src, "_inc/fonts/ChangaOne-Italic.ttf"))
    glyphs, cmap, upm = font.getGlyphSet(), font.getBestCmap(), font["head"].unitsPerEm

    def text_logo(text, dest):
        """System name as glyph outlines (ES' SVG renderer has no text support)."""
        x, paths = 0, []
        for ch in text.upper():
            g = cmap.get(ord(ch))
            if g is None:
                x += upm * 0.3
                continue
            pen = SVGPathPen(glyphs)
            glyphs[g].draw(TransformPen(pen, (1, 0, 0, -1, x, 0)))
            paths.append(pen.getCommands())
            x += glyphs[g].width
        h = int(upm * 0.95)
        with open(dest, "w") as f:
            f.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 {-int(upm*0.8)} {int(x)} {h}" '
                    f'width="{int(x)/10:.0f}" height="{h/10:.0f}"><path fill="#fff" d="{" ".join(paths)}"/></svg>')

    # collections use the upstream names as-is
    names = systems + [n[:-4] for n in os.listdir(os.path.join(src, "_inc/systems/artwork-default"))
                       if n.startswith("auto-") or n == "custom-collections.png"]

    for variant, art_set in VARIANTS.items():
        out = os.path.join(HERE, "dist", variant)
        if os.path.exists(out):
            shutil.rmtree(out)
        for d in ("fonts", "images", "sounds"):
            shutil.copytree(os.path.join(src, "_inc", d), os.path.join(out, "_inc", d))
        art_out = os.path.join(out, "_inc/systems/artwork")
        logo_out = os.path.join(out, "_inc/systems/logos")
        os.makedirs(art_out)
        os.makedirs(logo_out)
        art_dir = os.path.join(src, "_inc/systems", art_set)
        shutil.copy(os.path.join(art_dir, "_default.png"), art_out)

        generated = []
        for s in dict.fromkeys(names):
            o = ALIAS.get(s, s)
            art = os.path.join(art_dir, o + ".png")
            if not os.path.exists(art):
                art = os.path.join(art_dir, "_default.png")
            shutil.copy(art, os.path.join(art_out, s + ".png"))
            logo = os.path.join(logos_dir, o + ".svg")
            if os.path.exists(logo):
                shutil.copy(logo, os.path.join(logo_out, s + ".svg"))
            else:
                text_logo(fullnames.get(s, s), os.path.join(logo_out, s + ".svg"))
                generated.append(s)

        shutil.copy(os.path.join(HERE, "theme.xml"), out)
        shutil.copy(os.path.join(HERE, "LICENSE"), out)
        shutil.copy(os.path.join(HERE, "NOTICE.md"), out)
        shutil.make_archive(out, "zip", os.path.dirname(out), variant)
        print(f"{variant}: {len(os.listdir(art_out))} artworks, {len(generated)} generated logos -> {out}.zip")


if __name__ == "__main__":
    sys.exit(main())
