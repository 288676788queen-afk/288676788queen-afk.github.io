#!/usr/bin/env python3
"""Download free-licence photos from Wikimedia Commons, resize and compress for web into ./img/."""
import json, urllib.request, urllib.parse, io, os
from PIL import Image
UA = {'User-Agent': 'Mozilla/5.0 (concierge-site image builder; contact queenli0901@outlook.com)'}
os.makedirs('img', exist_ok=True)
SPEC = {  # name: (commons file, width, jpeg quality)
    'hk-harbour': ('Hong Kong Harbour Night 2019-06-11.jpg', 1800, 74),
    'hk-harbour-day': ('Overlook Hong Kong Island north coast, Victoria Harbour and Kowloon from middle section of Lugard Road at daytime (enlarged version and better contrast, revised).jpg', 1800, 76),
    'hk-harbour-ferry': ('On Victoria Harbour. Hong Kong. (29698588556).jpg', 1800, 76),
    'hk-harbour-dusk': ('Skyline and Victoria Harbour at dusk, view from Victoria Peak, Hong Kong, China - 香港，中国 (16215094838).jpg', 1800, 74),
    'repulse-bay': ('Repulse Bay 201501.jpg', 1800, 78),
    'guangzhou':  ('Canton Tower at Night 20230722.jpg', 1200, 76),
    'shenzhen':   ('Night of Civic Center Shenzhen from Lianhua Mountain.jpg', 1200, 76),
    'yumcha':     ('Dim Sum Breakfast.jpg', 1800, 76),
    'yumcha-tea': ('Simple one person of Yum Cha in the Chinese Restaurant at Tsuen Wan.jpg', 1200, 76),
    'dish-hargow': ('Ha Gow (Cantonese Shrimp Dumplings).jpeg', 800, 78),
    'dish-siumai': ('04 Siu Mai - East Harbor Seafood Palace.jpg', 800, 78),
    'dish-charsiubao': ('07 Char Siu Bao - Steamed Pork Buns - East Harbor Seafood Palace.jpg', 800, 78),
    'dish-cheungfun': ('A Rice noodles roll from Fat Kee Congee and Rice Noodle Rolls.jpg', 800, 78),
    'dish-eggtart': ('Two Egg Tarts CC 02 HK.jpg', 800, 78),
    'hk-harbour-kowloon': ('Vista del Puerto de Victoria desde Kowloon, Hong Kong, 2013-08-11, DD 18.JPG', 1800, 74),
    'hk-harbour-tst': ('2024-12-27 View of Wan Chai from Tsim Sha Tsui at night.jpg', 1800, 74),
    'starferry':  ('Star ferry Day star.jpg', 1800, 74),
    'medical':    ('2023 Stetoskop.jpg', 1600, 78),
    'chimelong-safari': ('Asian Elephant at Chimelong Safari Park, Guangzhou.jpg', 1600, 76),
    'chimelong-circus': ('2025 Chimelong International Circus 06.jpg', 1400, 74),
    'cantonfair': ('Aerial View, Canton Fair Complex 20230701-A.jpg', 1600, 74),
}
def get(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=90).read()
for name, (title, w, q) in SPEC.items():
    api = 'https://commons.wikimedia.org/w/api.php?' + urllib.parse.urlencode({
        'action': 'query', 'titles': 'File:' + title, 'prop': 'imageinfo', 'iiprop': 'url', 'iiurlwidth': w, 'format': 'json'})
    ii = list(json.loads(get(api))['query']['pages'].values())[0]['imageinfo'][0]
    im = Image.open(io.BytesIO(get(ii['thumburl']))).convert('RGB')
    if im.width > w:
        im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    im.save(f'img/{name}.jpg', quality=q, optimize=True, progressive=True)
    im.save(f'img/{name}.webp', quality=q - 4, method=6)
    if name == 'hk-harbour-dusk':
        W, H = 1200, 630
        r = max(W / im.width, H / im.height)
        o = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
        l, t = (o.width - W) // 2, (o.height - H) // 2
        o.crop((l, t, l + W, t + H)).save('img/og.jpg', quality=80, optimize=True)
    print(name, im.size)

for stale in ('img/hospital.jpg', 'img/hospital.webp'):
    if os.path.exists(stale):
        os.remove(stale)
