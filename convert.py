# Turns every image in inbox/<date>/ into a JPEG at ig/<date>/<name>.jpg that Instagram accepts.
# Instagram's API takes JPEG only, aspect ratio 4:5 (0.8) to 1.91:1. Images outside that get even margins
# in the card's own corner colour, never a crop, so no text is cut off. Existing outputs are left alone.
#   python convert.py [root]
import sys
from pathlib import Path
from PIL import Image

MIN_R, MAX_R, MAX_W = 0.8, 1.91, 1440


def fit(im):
    im = im.convert("RGB")
    w, h = im.size
    r = w / h
    bg = im.getpixel((0, 0))
    if r < MIN_R:  # too tall: widen
        nw = round(h * MIN_R)
        out = Image.new("RGB", (nw, h), bg); out.paste(im, ((nw - w) // 2, 0)); im = out
    elif r > MAX_R:  # too wide: heighten
        nh = round(w / MAX_R)
        out = Image.new("RGB", (w, nh), bg); out.paste(im, (0, (nh - h) // 2)); im = out
    if im.width > MAX_W:
        im = im.resize((MAX_W, round(im.height * MAX_W / im.width)), Image.LANCZOS)
    return im


def main(root="."):
    root = Path(root)
    done = 0
    for src in sorted((root / "inbox").glob("*/*")):
        if src.suffix.lower() not in (".png", ".jpg", ".jpeg"):
            continue
        dst = root / "ig" / src.parent.name / (src.stem + ".jpg")
        if dst.exists():
            continue
        dst.parent.mkdir(parents=True, exist_ok=True)
        with Image.open(src) as im:
            fit(im).save(dst, "JPEG", quality=90, optimize=True, progressive=False)
        print(f"{src} -> {dst}")
        done += 1
    print(f"converted {done}")


if __name__ == "__main__":
    main(*sys.argv[1:])
