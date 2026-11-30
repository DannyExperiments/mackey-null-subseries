"""Generate the labeled rare-event diagram with Pillow and macOS Arial."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

FONT = "/System/Library/Fonts/Supplemental/Arial.ttf"
BOLD = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"


def text(draw, xy, value, size, color, bold=False):
    draw.text(xy, value, font=ImageFont.truetype(BOLD if bold else FONT, size), fill=color)


frames = []
for last in (5, 9, 17, 33):
    frame = Image.new("RGB", (810, 338), "#14243e")
    draw = ImageDraw.Draw(frame)
    text(draw, (32, 28), "The coordinate indexed by a subseries S", 32, "#f2f6fd", True)
    text(draw, (32, 81), "Independent trials B_j, starting at J = 3", 23, "#a7b7cf")
    width = 744 / (last - 2)
    for index in range(3, last + 1):
        left = 32 + (index - 3) * width
        color = "#8d571f" if index == last else "#27566d"
        draw.rectangle((left, 125, left + width - 2, 178), fill=color)
        if last <= 17 or index in (3, last):
            text(draw, (left + 3, 140), str(index), 17, "#ffffff", True)
    text(draw, (32, 206), f"All failures through K = {last}", 24, "#f2f6fd")
    text(draw, (32, 240), f"3/{last + 1} ≈ {300 / (last + 1):.1f}%", 38, "#55dbcc", True)
    text(draw, (32, 296), "As K grows, the probability tends to zero for each fixed J.", 19, "#a7b7cf")
    frames.append(frame)

outfile = Path(__file__).with_name("rare-events.gif")
frames[0].save(outfile, save_all=True, append_images=frames[1:], duration=1450, loop=0)
