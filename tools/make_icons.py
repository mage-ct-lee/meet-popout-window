"""Draw the extension icons (16/32/48/128) and the store tile images.

The icon is a back window with a smaller front window popping out of it,
plus an arrow: "move into its own window". Plain shapes, no Google
artwork, so the icon cannot be mistaken for Google Meet's own logo.

Usage: python tools/make_icons.py
"""
from pathlib import Path

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
ICONS = ROOT / "src" / "icons"
STORE = ROOT / "store"

BG = (38, 70, 120, 255)        # dark blue tile
BACK = (160, 182, 214, 255)    # back window
FRONT = (255, 255, 255, 255)   # front window
BAR = (255, 170, 40, 255)      # title bar of the front window
S = 512                        # master size


def master():
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([16, 16, S - 16, S - 16], radius=96, fill=BG)
    # back window with its tab strip
    d.rounded_rectangle([70, 96, 360, 330], radius=22, fill=BACK)
    d.rectangle([70, 118, 360, 150], fill=BG)
    for x in (88, 150, 212):
        d.rounded_rectangle([x, 104, x + 52, 140], radius=8, fill=BACK)
    # front window, no tab strip
    d.rounded_rectangle([176, 206, 446, 420], radius=22, fill=FRONT)
    d.rounded_rectangle([176, 206, 446, 254], radius=22, fill=BAR)
    d.rectangle([176, 232, 446, 254], fill=BAR)
    # camera glyph inside the front window
    d.rounded_rectangle([248, 290, 336, 368], radius=12, fill=BG)
    d.polygon([(340, 329), (380, 298), (380, 360)], fill=BG)
    return img


def main():
    ICONS.mkdir(parents=True, exist_ok=True)
    STORE.mkdir(parents=True, exist_ok=True)
    big = master()
    for n in (16, 32, 48, 128):
        big.resize((n, n), Image.LANCZOS).save(ICONS / f"icon{n}.png")
    # Edge store logo: 300x300 (128 also accepted)
    big.resize((300, 300), Image.LANCZOS).save(STORE / "logo300.png")
    # Chrome small promo tile 440x280
    tile = Image.new("RGBA", (440, 280), BG)
    tile.alpha_composite(big.resize((200, 200), Image.LANCZOS), (120, 40))
    tile.convert("RGB").save(STORE / "promo440x280.png")
    print("icons written to", ICONS)


if __name__ == "__main__":
    main()
