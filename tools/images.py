"""Rebuilds website/img from the store artwork. Run from the project folder: python website/tools/images.py"""
from PIL import Image, ImageDraw, ImageFont
S, D, O = 'store-listing/', 'app/src/main/res/drawable-nodpi/', 'website/img/'

def save(im, name, q=82): im.save(O + name, quality=q, method=6)
def take(path, box=None, w=None):
    im = Image.open(path).convert('RGB')
    if box: im = im.crop(box)
    return im.resize((w, round(im.height * w / im.width)), Image.LANCZOS) if w else im

Image.open(D + 'title.webp').save(O + 'title.webp', quality=90, method=6)
save(take(S + 'source/feat1.png'), 'hero-wide.webp')
save(take(S + 'source/bridge.png', (0, 0, 1080, 1760)), 'hero-tall.webp')
save(take(S + 'source/hands.png', (0, 480, 1080, 1700), 860), 'hands.webp')
save(take(S + 'source/p_burst.png', (0, 380, 1080, 1780), 860), 'burst.webp')
for n in ('level', 'push', 'fall', 'refill'): save(take(D + f'help_{n}.webp', None, 640), f'step-{n}.webp', 80)
for n in ('cut', 'green', 'gold', 'blue', 'clay', 'ruby'): save(take(S + f'source/st_{n}.png', (90, 60, 550, 640), 420), f'glass-{n}.webp', 80)
take(S + 'icon-512x512.png', None, 192).save(O + 'icon.png', optimize=True)
take(S + 'feature-graphic-1024x500.png').save(O + 'share.jpg', quality=86)

# Headings are pictures of Cooper Black lettering, so the font itself is not put on the web.
font = ImageFont.truetype('C:/Windows/Fonts/COOPBL.TTF', 120)
for name, text, colour in (
    ('h-tray', 'Your phone is the tray', '#5a0f12'),
    ('h-ride', 'How a ride goes', '#fff3d6'),
    ('h-stops', 'Next stop?', '#fff3d6'),
    ('h-glasses', 'Collect all six', '#5a0f12'),
    ('h-share', 'Share the disaster', '#fff3d6'),
    ('h-privacy', 'Your privacy', '#5a0f12'),
    ('h-policy', 'Privacy policy', '#fff3d6'),
    ('h-lost', 'Wrong platform', '#fff3d6'),
):
    x0, y0, x1, y1 = font.getbbox(text)
    top, bottom = font.getbbox('Hd')[1], font.getbbox('yp')[3]
    im = Image.new('RGBA', (x1 - x0 + 4, bottom - top + 4), colour + '00')
    ImageDraw.Draw(im).text((2 - x0, 2 - top), text, font=font, fill=colour)
    im.save(O + name + '.webp', quality=90, method=6)
    print(name, im.size)
