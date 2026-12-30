"""Sample files for the screenshots: invented content only."""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

FONT = '/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'
NAMES = {
    'en': ('Documents', 'Travel plan', 'Garden map', 'Shopping list', 'Meeting notes',
           ['Day 1  Old town and harbor', 'Day 2  Mountain railway', 'Day 3  Museum and market']),
    'ja': ('書類', '旅行の予定', '庭の地図', '買い物リスト', '打ち合わせのメモ',
           ['1日目  旧市街と港', '2日目  登山鉄道', '3日目  博物館と市場']),
}


def page(title, lines):
    image = Image.new('RGB', (1240, 1754), 'white')
    draw = ImageDraw.Draw(image)
    draw.text((120, 140), title, font=ImageFont.truetype(FONT, 80), fill='#1c2733')
    for index, line in enumerate(lines):
        draw.text((120, 340 + index * 110), line, font=ImageFont.truetype(FONT, 48), fill='#1c2733')
    return image


def garden():
    image = Image.new('RGB', (1200, 900), '#cfe8c6')
    draw = ImageDraw.Draw(image)
    draw.rectangle((90, 90, 520, 380), fill='#a5673f')
    draw.ellipse((700, 120, 1080, 420), fill='#5aa9e6')
    for x in range(120, 1100, 140):
        draw.ellipse((x, 560, x + 90, 650), fill='#3c8d40')
    return image


for folder, plan, garden_map, shopping, notes, lines in NAMES.values():
    out = Path(sys.argv[1]) / folder
    out.mkdir(parents=True)
    page(plan, lines).save(out / f'{plan}.pdf')
    garden().save(out / f'{garden_map}.png')
    (out / f'{shopping}.txt').write_text('\n'.join(lines), encoding='utf-8')
    (out / f'{notes}.md').write_text(f'# {notes}\n', encoding='utf-8')
