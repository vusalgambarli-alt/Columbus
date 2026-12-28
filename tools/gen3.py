exec(open('tools/gen2.py').read())
# Recent Repairs blog. Every post is one JSON file in blog/posts/ (see tools/BLOG.md for the format).
# Photos live in blog/img/. A photo that is not there yet (waiting for tools/fetch_blog_photos.py) is left out;
# a post with no photo at all is not published yet.
import glob, datetime, re

APP_PATH = {v: f'/{k}/' for k, v in APP.items()}


def _date(s):
    return datetime.date.fromisoformat(s)


def _nice(s):
    d = _date(s)
    return f'{d.strftime("%B")} {d.day}, {d.year}'


def _short_date(s):
    d = _date(s)
    return f'{d.strftime("%b")} {d.day}, {d.year}'


def _area_path(city):
    if not city:
        return None
    key = city.strip().lower()
    for c in CITIES:
        if c['name'].lower() == key:
            p = f'/areas/{c["slug"]}/'
            return p if os.path.exists('.' + p + 'index.html') else None
    return None


# Location check: a post must not name another state or another site's city.
WRONG_PLACES = [r'\bPennsylvania\b', r', PA\b', r'\bPittsburgh\b', r'\bCleveland\b', r'\bCincinnati\b']


def _wrong_place(P):
    txt = json.dumps({k: P.get(k) for k in ('title', 'seo_title', 'desc', 'card_title', 'card_text', 'sections', 'photos')}, ensure_ascii=False)
    return [w for w in WRONG_PLACES if re.search(w, txt)]


def _brand_path(brand):
    if not brand:
        return None
    p = f'/brands/{brand.lower().replace(" ", "-")}-appliance-repair/'
    return p if os.path.exists('.' + p + 'index.html') else None


POSTS = []
for f in sorted(glob.glob('blog/posts/*.json')):
    P = json.load(open(f, encoding='utf8'))
    _bad = _wrong_place(P)
    if _bad:
        print('skip (wrong place name ' + ', '.join(_bad) + '):', f)
        continue
    P['photos'] = [x for x in P.get('photos', []) if os.path.exists('blog/img/' + x['file'])]
    if not P['photos']:
        print('skip (no photo yet):', f)
        continue
    POSTS.append(P)
# Newest PUBLISHED first (owners, Dec 27 2026): a post published today goes to the top of the list even if the
# repair was weeks ago, and its card shows the publish date. A post with a future publish date keeps its repair date.
def _list_date(P):
    pub = str(P.get('published') or '')
    return pub if pub and pub <= str(datetime.date.today()) else P['repair_date']


POSTS.sort(key=lambda P: (_list_date(P), P['repair_date'], P['slug']), reverse=True)


def _figure(x):
    w, h = x.get('width', 960), x.get('height', 1280)
    return (f'<figure style="margin:18px 0"><img src="/blog/img/{x["file"]}" alt="{e(x["alt"])}" width="{w}" height="{h}" loading="lazy" '
            f'style="width:100%;max-width:420px;height:auto;border-radius:10px;display:block">'
            f'<figcaption style="font-size:13px;color:var(--gray-700);margin-top:6px">{e(x.get("caption", ""))}</figcaption></figure>')


for P in POSTS:
    p = f'/blog/{P["slug"]}/'
    area = _area_path(P['city'])
    svc = APP_PATH.get(P['appliance'])
    brand = _brand_path(P.get('brand'))
    out = ''
    for s in P['sections']:
        part = f'\n<h2>{e(s["h"])}</h2>\n{s["html"]}\n'
        for i, x in enumerate(P['photos']):
            part = part.replace('{photo:%d}' % i, _figure(x))
        part = re.sub(r'\{photo:\d+\}', '', part)  # photo not available
        out += part.replace('{PHONE}', PHONE).replace('{TEL}', TEL)
    # closing call to action with internal links
    links = []
    if area:
        links.append(f'We serve <a href="{area}">{e(P["city"])}</a> and all of Greater Columbus.')
    else:
        links.append('We serve all of <a href="/areas/">Greater Columbus</a>.')
    more = []
    if svc:
        more.append(f'<a href="{svc}">{e(P["appliance"].lower())} repair</a>')
    if brand:
        more.append(f'<a href="{brand}">{e(P["brand"])} appliance repair</a>')
    if more:
        links.append('More on ' + ' and '.join(more) + '.')
    if not P.get('own_cta'):
        out += f'<p>Need help with the same problem? Call us at <a href="tel:{TEL}">{PHONE}</a> or <a href="/#book">book online</a>. ' + ' '.join(links) + '</p>\n'
    body = (f'<section><div class="container" style="max-width:820px">\n'
            f'<p style="color:var(--gray-700);font-size:14px">Repair date: {_nice(P["repair_date"])} · {e(P["city"])}, OH ({e(P["zip"])}) · {e(P["appliance"])} repair</p>\n'
            f'{out}</div></section>\n'
            f'<section class="alt"><div class="container">\n'
            + links_block("Related guides", [tuple(x) for x in P.get('related', [])] + ([(f"Appliance repair in {P['city']}", area)] if area else [("Areas we serve", "/areas/")]) + ([(P["appliance"] + " repair", svc)] if svc else []) + [("More recent repairs", "/blog/")]) +
            '\n</div></section>')
    art = {"@context": "https://schema.org", "@type": "Article", "headline": P['title'], "description": P['desc'],
           "image": [SITE + '/blog/img/' + x['file'] for x in P['photos']],
           "datePublished": P['published'], "dateModified": P.get('modified', P['published']),
           "author": {"@type": "Organization", "name": "Columbus Appliance Repair"}, "publisher": {"@id": BUSINESS_ID},
           "mainEntityOfPage": SITE + p}
    if P.get('product_name'):
        art["about"] = {"@type": "Product", "name": P['product_name']}
        if P.get('brand'):
            art["about"]["brand"] = {"@type": "Brand", "name": P['brand']}
    paths.append(page(p, P['seo_title'], P['desc'], e(P['title']), (f'A real repair from our technicians in {e(P["city"])}, Ohio.' if P.get('city') else 'A real repair from our technicians.'), body,
                      [H, ('Recent Repairs', '/blog/'), (P['short'], p)], [art], appliance=P['appliance'] if P['appliance'] in APP.values() else None))


def _cover(P):
    return next((x for x in P['photos'] if x.get('cover')), P['photos'][0])


cards = ''.join(
    f'<a class="post-card" href="/blog/{P["slug"]}/"><div class="post-thumb"><img src="/blog/img/{_cover(P)["file"]}" alt="{e(_cover(P).get("card_alt", _cover(P)["alt"]))}" loading="lazy"></div>'
    f'<div class="post-body"><div class="post-meta">{_short_date(_list_date(P))} · {e(P["city"])}, OH · {e(P["appliance"])}</div>'
    f'<h3>{e(P["card_title"])}</h3><p>{e(P["card_text"])}</p><span class="post-more">Read the repair →</span></div></a>\n'
    for P in POSTS)
hub = f'''<section><div class="container">
<p style="max-width:720px">Real jobs from our technicians across Greater Columbus: what broke, why, and how we fixed it. Customer details are kept private.</p>
<div class="post-grid">
{cards or '<p>The first repair stories from our Columbus technicians are on their way. Meanwhile, see our <a href="/guides/">repair guides</a>.</p>'}</div>
</div></section>'''
paths.append(page('/blog/', 'Recent Appliance Repairs in Columbus | Columbus Appliance Repair', 'Real appliance repairs from our technicians across Greater Columbus: the problem, the cause and the fix.',
                  'Recent <span class="accent">Repairs</span>', 'Real jobs from our technicians across Greater Columbus.', hub, [H, ('Recent Repairs', '/blog/')]))

# home page: the 3 newest posts between the RECENT-POSTS markers
home_cards = ''.join(f'''      <a href="/blog/{P["slug"]}/" style="display:flex;flex-direction:column;background:#fff;border:1px solid var(--gray-300);border-radius:14px;overflow:hidden;text-decoration:none;color:inherit">
        <div style="aspect-ratio:4/3;overflow:hidden"><img src="/blog/img/{_cover(P)["file"]}" alt="{e(_cover(P).get("card_alt", _cover(P)["alt"]))}" loading="lazy" style="width:100%;height:100%;object-fit:cover;object-position:center 30%;display:block"></div>
        <div style="padding:18px 20px 20px"><div style="font-size:12px;color:var(--gray-500);text-transform:uppercase;letter-spacing:.04em;font-weight:600;margin-bottom:8px">{e(P["city"])}, OH · {e(P["appliance"])}</div><h3 style="font-size:18px;line-height:1.3;margin-bottom:8px">{e(P["card_title"])}</h3><span style="color:var(--primary);font-weight:700;font-size:14px">Read the repair →</span></div>
      </a>
''' for P in POSTS[:3])
_home = open('index.html', encoding='utf8').read()
_new = re.sub(r'(<!-- RECENT-POSTS:START -->\n).*?(\s*<!-- RECENT-POSTS:END -->)', lambda m: m.group(1) + home_cards.rstrip('\n') + m.group(2), _home, flags=re.S)
if _new != _home:
    open('index.html', 'w', encoding='utf8').write(_new)

open('tools/paths.json', 'w').write(json.dumps(paths))
print(len(paths), 'pages,', len(POSTS), 'posts')

# sitemap
_all = ['/'] + paths
open('sitemap.xml', 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'  <url><loc>{SITE}{x}</loc><lastmod>{datetime.date.today()}</lastmod></url>\n' for x in _all) + '</urlset>\n')
