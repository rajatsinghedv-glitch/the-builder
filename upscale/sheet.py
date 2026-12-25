import os, sys
from PIL import Image, ImageDraw, ImageFont
F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 18)
names = sorted(os.listdir('upscale/in')); T = 360
sh = Image.new('RGB', (T * 2 + 30, 50 + len(names) * (T + 34)), (18, 16, 26)); d = ImageDraw.Draw(sh)
d.text((10, 12), 'LEFT: Nova abhi        RIGHT: AI sharp (2x)', fill=(170, 120, 255), font=F)
for i, n in enumerate(names):
    a = Image.open(f'upscale/in/{n}').convert('RGB'); b = Image.open(f'upscale/out/{n}').convert('RGB')
    y = 50 + i * (T + 34)
    sh.paste(a.resize((T, T), Image.BILINEAR), (10, y)); sh.paste(b.resize((T, T), Image.BILINEAR), (T + 20, y))
    d.text((10, y + T + 6), f'{n[:-4]}  {a.size[0]}x{a.size[1]} -> {b.size[0]}x{b.size[1]}', fill=(255, 255, 255), font=F)
sh.save('upscale/compare.jpg', quality=85)
