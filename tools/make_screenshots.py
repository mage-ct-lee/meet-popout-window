"""Draw the 1280x800 store screenshots (one per listing language).

A diagram, not a capture: left, a browser window whose tab strip holds a
meeting tab among others; right, the same browser with the meeting moved
into a window of its own (no tab strip), titled the way the meeting page
titles itself. No service logos are drawn.

Usage: python tools/make_screenshots.py
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
STORE = ROOT / "store"
FONT = "C:/Windows/Fonts/msjh.ttc"      # Microsoft JhengHei
FONT_BOLD = "C:/Windows/Fonts/msjhbd.ttc"

BG = (240, 244, 250)
INK = (30, 40, 60)
FRAME = (255, 255, 255)
STRIP = (222, 228, 238)
TAB = (250, 251, 253)
ACCENT = (38, 70, 120)
BAR = (255, 170, 40)
TILE = (60, 72, 92)
FACE = (150, 165, 190)

TEXT = {
    "en": {
        "title": "Every web meeting gets a window of its own",
        "sub": "Google Meet · Zoom · Microsoft Teams · Webex"
               " — record just the meeting window",
        "before": "Before: the meeting is one tab among many",
        "after": "After: moved out automatically, no tab strip",
        "tabs": ["Mail", "Calendar", "Meet - abc-defg-hij", "Docs"],
        "left": ["Mail", "Calendar", "Docs"],
        "win": "Meet - abc-defg-hij",
    },
    "zh_TW": {
        "title": "每場網頁會議都有自己的視窗",
        "sub": "Google Meet · Zoom · Microsoft Teams · Webex"
               "　— 錄影只錄會議視窗",
        "before": "之前：會議只是一堆分頁中的一個",
        "after": "之後：自動移到獨立視窗，沒有分頁列",
        "tabs": ["郵件", "日曆", "Meet - abc-defg-hij", "文件"],
        "left": ["郵件", "日曆", "文件"],
        "win": "Meet - abc-defg-hij",
    },
}


def font(size, bold=False):
    return ImageFont.truetype(FONT_BOLD if bold else FONT, size)


def browser(d, box, tabs, active=None):
    """A browser window with a tab strip; returns the content box."""
    x0, y0, x1, y1 = box
    d.rounded_rectangle(box, radius=14, fill=FRAME, outline=(190, 200, 215),
                        width=2)
    d.rounded_rectangle([x0, y0, x1, y0 + 44], radius=14, fill=STRIP)
    d.rectangle([x0, y0 + 30, x1, y0 + 44], fill=STRIP)
    w = min(150, (x1 - x0 - 30) // max(1, len(tabs)))
    for i, name in enumerate(tabs):
        tx = x0 + 12 + i * (w + 4)
        hot = name == active
        d.rounded_rectangle([tx, y0 + 8, tx + w, y0 + 44], radius=8,
                            fill=BAR if hot else TAB)
        d.text((tx + 10, y0 + 15), name[:16], font=font(14, hot), fill=INK)
    d.rectangle([x0 + 2, y0 + 44, x1 - 2, y0 + 80], fill=TAB)
    d.rounded_rectangle([x0 + 16, y0 + 52, x1 - 16, y0 + 72], radius=10,
                        fill=STRIP)
    return [x0 + 16, y0 + 92, x1 - 16, y1 - 16]


def page_lines(d, box):
    x0, y0, x1, y1 = box
    y = y0
    while y + 14 < y1:
        d.rounded_rectangle([x0, y, x0 + (x1 - x0) * (0.9 if (y // 26) % 3
                             else 0.6), y + 12], radius=6, fill=STRIP)
        y += 26


def meeting(d, box, title):
    """A popup window: title bar only, then a 2x2 video grid."""
    x0, y0, x1, y1 = box
    d.rounded_rectangle(box, radius=14, fill=TILE, outline=ACCENT, width=4)
    d.rounded_rectangle([x0, y0, x1, y0 + 46], radius=14, fill=BAR)
    d.rectangle([x0, y0 + 30, x1, y0 + 46], fill=BAR)
    d.text((x0 + 18, y0 + 11), title, font=font(20, True), fill=INK)
    gx0, gy0, gx1, gy1 = x0 + 16, y0 + 62, x1 - 16, y1 - 70
    cw, ch = (gx1 - gx0 - 12) / 2, (gy1 - gy0 - 12) / 2
    for r in range(2):
        for c in range(2):
            tx, ty = gx0 + c * (cw + 12), gy0 + r * (ch + 12)
            d.rounded_rectangle([tx, ty, tx + cw, ty + ch], radius=10,
                                fill=(78, 92, 115))
            cx, cy = tx + cw / 2, ty + ch / 2
            d.ellipse([cx - 26, cy - 40, cx + 26, cy + 12], fill=FACE)
            d.pieslice([cx - 48, cy + 8, cx + 48, cy + 90], 180, 360,
                       fill=FACE)
    # call controls
    cy = y1 - 38
    for i, col in enumerate([(90, 105, 130), (90, 105, 130), (220, 60, 60)]):
        cx = (x0 + x1) / 2 + (i - 1) * 64
        d.ellipse([cx - 22, cy - 22, cx + 22, cy + 22], fill=col)


def draw(lang):
    t = TEXT[lang]
    img = Image.new("RGB", (1280, 800), BG)
    d = ImageDraw.Draw(img)
    d.text((60, 40), t["title"], font=font(44, True), fill=INK)
    d.text((62, 104), t["sub"], font=font(22), fill=(80, 95, 120))

    # before
    d.text((60, 170), t["before"], font=font(20, True), fill=ACCENT)
    content = browser(d, [60, 210, 560, 740], t["tabs"], active=t["tabs"][2])
    page_lines(d, content)

    # arrow
    d.polygon([(585, 450), (625, 450), (625, 430), (665, 475), (625, 520),
               (625, 500), (585, 500)], fill=ACCENT)

    # after
    d.text((690, 170), t["after"], font=font(20, True), fill=ACCENT)
    content = browser(d, [690, 210, 1110, 560], t["left"])
    page_lines(d, content)
    meeting(d, [820, 330, 1230, 760], t["win"])
    img.save(STORE / f"screenshot-{lang}.png")


def main():
    STORE.mkdir(parents=True, exist_ok=True)
    for lang in TEXT:
        draw(lang)
    print("screenshots written to", STORE)


if __name__ == "__main__":
    main()
