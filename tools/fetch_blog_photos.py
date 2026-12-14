"""Download blog photos from the Proliance CRM for posts in blog/posts/*.json.

Runs in the GitHub deploy workflow (the CRM is not reachable from elsewhere). For every photo entry that has
"crm_attachment" and whose file is not in blog/img/ yet, it downloads the job photo from
https://www.hub-proliance.com/api/public/blog-photo/<id> (needs the BLOG_PHOTO_TOKEN secret), then:
  - turns it upright (EXIF orientation), blurs the "blur" boxes (fractions of width/height: [x0, y0, x1, y1]),
  - resizes to max 960 px wide, saves as WebP with NO metadata (EXIF/GPS removed).
Missing token or a failed download only prints a warning; the generator leaves that photo out.
"""
import glob, io, json, os, sys, urllib.request

from PIL import Image, ImageFilter, ImageOps

CRM = os.environ.get('CRM_URL', 'https://www.hub-proliance.com')
TOKEN = os.environ.get('BLOG_PHOTO_TOKEN', '')


def fetch(att_id):
    req = urllib.request.Request(f'{CRM}/api/public/blog-photo/{att_id}', headers={'Authorization': f'Bearer {TOKEN}', 'User-Agent': 'site-build'})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read()


def process(raw, blur):
    im = ImageOps.exif_transpose(Image.open(io.BytesIO(raw))).convert('RGB')
    W, H = im.size
    for b in blur or []:
        x0, y0, x1, y1 = int(b[0] * W), int(b[1] * H), int(b[2] * W), int(b[3] * H)
        if x1 > x0 and y1 > y0:
            region = im.crop((x0, y0, x1, y1))
            # pixelate then blur: unreadable at any zoom
            small = region.resize((max(1, (x1 - x0) // 24), max(1, (y1 - y0) // 24)))
            im.paste(small.resize(region.size).filter(ImageFilter.GaussianBlur(12)), (x0, y0))
    if W > 960:
        im = im.resize((960, round(H * 960 / W)), Image.LANCZOS)
    clean = Image.frombytes('RGB', im.size, im.tobytes())  # fresh image: no metadata carried over
    out = io.BytesIO()
    clean.save(out, 'WEBP', quality=80, method=6)
    return out.getvalue(), clean.size


changed = False
os.makedirs('blog/img', exist_ok=True)
for f in sorted(glob.glob('blog/posts/*.json')):
    post = json.load(open(f, encoding='utf8'))
    dirty = False
    for ph in post.get('photos', []):
        dest = os.path.join('blog/img', ph['file'])
        if os.path.exists(dest) or not ph.get('crm_attachment'):
            continue
        if not TOKEN:
            print(f'WARNING: BLOG_PHOTO_TOKEN not set, cannot fetch {ph["file"]}')
            continue
        try:
            data, (w, h) = process(fetch(ph['crm_attachment']), ph.get('blur'))
        except Exception as ex:  # noqa: BLE001
            print(f'WARNING: {ph["file"]}: {ex}')
            continue
        open(dest, 'wb').write(data)
        ph['width'], ph['height'] = w, h
        dirty = changed = True
        print('fetched', dest, w, h, len(data), 'bytes')
    if dirty:
        json.dump(post, open(f, 'w', encoding='utf8'), indent=1, ensure_ascii=False)
sys.exit(0)
