"""Save a generated preview as assets/art/<ID>.jpg (enlarged to 480px for the picture card).
    python3 tools/save_art.py LS001=/path/to/preview.png LS003=/path/...
"""
import sys
from pathlib import Path
from PIL import Image, ImageFilter
out = Path(__file__).resolve().parent.parent / "assets" / "art"
out.mkdir(parents=True, exist_ok=True)
for arg in sys.argv[1:]:
    wid, path = arg.split("=", 1)
    im = Image.open(path).convert("RGB")
    if im.width < 480:
        im = im.resize((480, 480), Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=1.2, percent=60, threshold=2))
    else:
        im.thumbnail((480, 480))
    im.save(out / f"{wid}.jpg", quality=88, optimize=True)
    print("saved", wid)
