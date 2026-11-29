"""Visual card generators (Reddit dark-mode post card overlay)."""

from __future__ import annotations

from pathlib import Path
from typing import Optional

from PIL import Image, ImageDraw, ImageFont

_FONT_CANDIDATES_BOLD = [
    "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
    "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
    "C:/Windows/Fonts/arialbd.ttf",
]
_FONT_CANDIDATES_REGULAR = [
    "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
    "/System/Library/Fonts/Supplemental/Arial.ttf",
    "C:/Windows/Fonts/arial.ttf",
]


def _load_font(candidates: list[str], size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    for path in candidates:
        if Path(path).is_file():
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def _wrap_text(
    text: str,
    font: ImageFont.FreeTypeFont | ImageFont.ImageFont,
    max_width: int,
    draw: ImageDraw.ImageDraw,
) -> list[str]:
    words = text.split()
    lines: list[str] = []
    current_line: list[str] = []
    for word in words:
        test_line = " ".join(current_line + [word])
        bbox = draw.textbbox((0, 0), test_line, font=font)
        if (bbox[2] - bbox[0]) <= max_width:
            current_line.append(word)
        else:
            if current_line:
                lines.append(" ".join(current_line))
            current_line = [word]
    if current_line:
        lines.append(" ".join(current_line))
    return lines


def generate_reddit_card(
    title: str,
    output_path: str | Path,
    subreddit: str = "r/tifu",
    author: str = "u/Storyteller",
    time_str: str = "8 hr. ago",
    upvotes: str = "24.8k",
    comments: str = "1.4k",
    font_bold_path: Optional[str] = None,
    font_regular_path: Optional[str] = None,
) -> Path:
    """Render an authentic dark-mode Reddit post card PNG with transparent margins."""
    bold_candidates = [font_bold_path] + _FONT_CANDIDATES_BOLD if font_bold_path else _FONT_CANDIDATES_BOLD
    reg_candidates = [font_regular_path] + _FONT_CANDIDATES_REGULAR if font_regular_path else _FONT_CANDIDATES_REGULAR

    card_width = 980
    padding_x = 44
    padding_y = 36

    font_sub = _load_font(bold_candidates, 30)
    font_meta = _load_font(reg_candidates, 24)
    font_title = _load_font(bold_candidates, 38)
    font_footer = _load_font(bold_candidates, 24)
    icon_font = _load_font(bold_candidates, 22)

    dummy_draw = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    title_lines = _wrap_text(title, font_title, card_width - (padding_x * 2), dummy_draw)

    line_height = 48
    title_total_h = max(1, len(title_lines)) * line_height
    header_h = 56
    footer_h = 52
    spacing = 24
    card_height = padding_y + header_h + spacing + title_total_h + spacing + footer_h + padding_y

    img = Image.new("RGBA", (card_width, card_height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    draw.rounded_rectangle(
        [(0, 0), (card_width - 1, card_height - 1)],
        radius=24,
        fill=(26, 26, 27, 245),
        outline=(60, 62, 65, 255),
        width=2,
    )

    icon_radius = 24
    icon_center = (padding_x + icon_radius, padding_y + icon_radius)
    draw.ellipse(
        [
            (icon_center[0] - icon_radius, icon_center[1] - icon_radius),
            (icon_center[0] + icon_radius, icon_center[1] + icon_radius),
        ],
        fill=(255, 69, 0, 255),
    )
    draw.text((icon_center[0] - 10, icon_center[1] - 13), "r/", font=icon_font, fill=(255, 255, 255, 255))

    sub_x = icon_center[0] + icon_radius + 18
    sub_y = padding_y + 4
    draw.text((sub_x, sub_y), subreddit, font=font_sub, fill=(255, 255, 255, 255))

    sub_bbox = draw.textbbox((sub_x, sub_y), subreddit, font=font_sub)
    meta_x = sub_bbox[2] + 12
    draw.text((meta_x, sub_y + 4), f"• Posted by {author} • {time_str}", font=font_meta, fill=(130, 134, 138, 255))

    curr_y = padding_y + header_h + spacing
    for line in title_lines:
        draw.text((padding_x, curr_y), line, font=font_title, fill=(235, 238, 240, 255))
        curr_y += line_height

    footer_y = curr_y + spacing
    draw.rounded_rectangle([(padding_x, footer_y), (padding_x + 170, footer_y + 44)], radius=22, fill=(39, 40, 42, 255))
    draw.text((padding_x + 22, footer_y + 8), f"▲  {upvotes}", font=font_footer, fill=(255, 69, 0, 255))

    comm_x = padding_x + 188
    draw.rounded_rectangle([(comm_x, footer_y), (comm_x + 180, footer_y + 44)], radius=22, fill=(39, 40, 42, 255))
    draw.text((comm_x + 22, footer_y + 8), f"💬  {comments}", font=font_footer, fill=(180, 184, 188, 255))

    out = Path(output_path)
    out.parent.mkdir(parents=True, exist_ok=True)
    img.save(out, "PNG")
    return out
