import os
import re
import json
import urllib.request
import time
import ssl

WORKSPACE = r"d:\susancarriercom"

CORE_PAGES = [
    "index.html", "index.php", "carina.html", "chermside.html",
    "south-bank.html", "wynnum.html", "mt-gravatt.html", "new-farm.html",
    "paddington.html", "gold-coast.html", "canberra.html", "about_us.html",
    "book.html", "reiki.html", "spells.html", "haunted_house.html", "happy_home.html",
    "tarot-readings-brisbane.html", "phone-psychic-readings-australia.html"
]

all_html = [f for f in os.listdir(WORKSPACE) if f.endswith(('.html', '.php')) and not f.startswith('.')]

def analyze_page(filepath, filename):
    with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
        c = f.read()

    title_m = re.search(r'<title>(.*?)</title>', c, re.I | re.S)
    title = title_m.group(1).strip() if title_m else ""

    desc_m = re.search(r'<meta\s+[^>]*name=["\']description["\'][^>]*content=["\'](.*?)["\']', c, re.I)
    if not desc_m:
        desc_m = re.search(r'<meta\s+[^>]*content=["\'](.*?)["\'][^>]*name=["\']description["\']', c, re.I)
    desc = desc_m.group(1).strip() if desc_m else ""

    canon_m = re.search(r'<link\s+[^>]*rel=["\']canonical["\'][^>]*href=["\'](.*?)["\']', c, re.I)
    canon = canon_m.group(1).strip() if canon_m else ""

    h1s = re.findall(r'<h1[^>]*>(.*?)</h1>', c, re.I | re.S)
    clean_h1s = [re.sub(r'<[^>]+>', '', h).strip() for h in h1s]

    imgs = re.findall(r'<img\s+[^>]*>', c, re.I)
    imgs_no_alt = [img for img in imgs if 'alt=' not in img.lower() or re.search(r'alt=["\']\s*["\']', img, re.I)]

    schemas = re.findall(r'<script\s+type=["\']application/ld\+json["\']>(.*?)</script>', c, re.I | re.S)
    schema_types = []
    schema_valid = True
    for s in schemas:
        try:
            data = json.loads(s.strip())
            if '@graph' in data:
                for item in data['@graph']:
                    if '@type' in item:
                        schema_types.append(item['@type'])
            elif '@type' in data:
                schema_types.append(data['@type'])
        except Exception:
            schema_valid = False

    ga4 = 'G-8D5H1SD9EM' in c
    tracker = 'seo-tracker.js' in c
    viewport = 'name="viewport"' in c.lower() or "name='viewport'" in c.lower()
    og_title = bool(re.search(r'property=["\']og:title["\']', c, re.I))
    og_desc = bool(re.search(r'property=["\']og:description["\']', c, re.I))
    og_image = bool(re.search(r'property=["\']og:image["\']', c, re.I))

    # Internal links
    links = re.findall(r'href=["\']([^"\']+)["\']', c, re.I)
    internal_broken = []
    for link in links:
        if link.startswith(('#', 'mailto:', 'tel:', 'javascript:', 'http://', 'https://')):
            continue
        # strip query and anchor
        clean_link = link.split('?')[0].split('#')[0]
        if not clean_link:
            continue
        target_path = os.path.join(WORKSPACE, clean_link.replace('/', os.sep))
        if not os.path.exists(target_path):
            internal_broken.append(link)

    return {
        'file': filename,
        'title': title,
        'title_len': len(title),
        'desc': desc,
        'desc_len': len(desc),
        'canonical': canon,
        'h1_count': len(clean_h1s),
        'h1s': clean_h1s,
        'img_count': len(imgs),
        'img_no_alt': len(imgs_no_alt),
        'has_schema': len(schemas) > 0,
        'schema_valid': schema_valid and len(schemas) > 0,
        'schemas': schema_types,
        'ga4': ga4,
        'tracker': tracker,
        'viewport': viewport,
        'has_og': og_title and og_desc and og_image,
        'broken_links_count': len(internal_broken),
        'broken_links': internal_broken[:5]
    }

def main():
    print("--- CORE PAGES AUDIT ---")
    core_results = []
    for p in CORE_PAGES:
        fp = os.path.join(WORKSPACE, p)
        if os.path.exists(fp):
            core_results.append(analyze_page(fp, p))

    print(f"Audited {len(core_results)} core pages.")
    for r in core_results:
        print(f"Page: {r['file']}")
        print(f"  Title ({r['title_len']} chars): {r['title']}")
        print(f"  Desc ({r['desc_len']} chars): {r['desc'][:60]}...")
        print(f"  Canonical: {r['canonical'] or 'MISSING'}")
        print(f"  H1 count: {r['h1_count']} | Viewport: {r['viewport']} | GA4: {r['ga4']} | Tracker: {r['tracker']}")
        print(f"  Schema: {r['schemas'] if r['has_schema'] else 'None'} (Valid: {r['schema_valid']})")
        print(f"  Images: {r['img_count']} total, {r['img_no_alt']} missing/empty alt")
        print(f"  OpenGraph: {r['has_og']} | Broken Links: {r['broken_links_count']}")
        print()

    print("--- ENTIRE SITE SUMMARY (All 66 HTML/PHP Files) ---")
    all_results = [analyze_page(os.path.join(WORKSPACE, f), f) for f in all_html]
    pages_with_title = sum(1 for r in all_results if r['title_len'] > 0)
    pages_with_desc = sum(1 for r in all_results if r['desc_len'] > 0)
    pages_with_canon = sum(1 for r in all_results if r['canonical'])
    pages_with_ga4 = sum(1 for r in all_results if r['ga4'])
    pages_with_tracker = sum(1 for r in all_results if r['tracker'])
    pages_with_schema = sum(1 for r in all_results if r['has_schema'])
    pages_with_viewport = sum(1 for r in all_results if r['viewport'])
    total_imgs = sum(r['img_count'] for r in all_results)
    total_missing_alt = sum(r['img_no_alt'] for r in all_results)

    print(f"Total Pages Analyzed: {len(all_results)}")
    print(f"Pages with <title>: {pages_with_title}/{len(all_results)}")
    print(f"Pages with meta description: {pages_with_desc}/{len(all_results)}")
    print(f"Pages with viewport (mobile-friendly): {pages_with_viewport}/{len(all_results)}")
    print(f"Pages with canonical tag: {pages_with_canon}/{len(all_results)}")
    print(f"Pages with GA4 tracking: {pages_with_ga4}/{len(all_results)}")
    print(f"Pages with Core Web Vitals tracker: {pages_with_tracker}/{len(all_results)}")
    print(f"Pages with Schema.org JSON-LD: {pages_with_schema}/{len(all_results)}")
    print(f"Images across site: {total_imgs} total, {total_missing_alt} missing/empty alt tags")

if __name__ == '__main__':
    main()
