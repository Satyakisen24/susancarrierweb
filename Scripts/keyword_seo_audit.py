import os
import re
import json
import sys

if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')


WORKSPACE = r"d:\susancarriercom"
CORE_PAGES = [
    "index.html", "carina.html", "chermside.html", "south-bank.html",
    "wynnum.html", "mt-gravatt.html", "new-farm.html", "paddington.html",
    "gold-coast.html", "canberra.html", "about_us.html", "book.html",
    "reiki.html", "spells.html", "haunted_house.html", "happy_home.html",
    "tarot-readings-brisbane.html", "phone-psychic-readings-australia.html"
]

KEYWORDS = [
    "psychic brisbane",
    "clairvoyant brisbane",
    "psychic medium brisbane",
    "tarot readings brisbane",
    "medium readings brisbane",
    "house clearings brisbane",
    "demon protection",
    "phone psychic readings australia",
    "angel readings brisbane",
    "reiki brisbane",
    "spiritual healer brisbane",
    "psychic carina",
    "psychic chermside",
    "psychic south bank",
    "psychic new farm",
    "psychic paddington",
    "psychic mt gravatt",
    "psychic wynnum",
    "psychic gold coast",
    "psychic canberra",
    "accurate psychic",
    "best psychic brisbane"
]

def analyze_keywords():
    matrix = []
    for p in CORE_PAGES:
        fp = os.path.join(WORKSPACE, p)
        if not os.path.exists(fp):
            continue
        with open(fp, "r", encoding="utf-8", errors="ignore") as f:
            raw = f.read()

        # Title
        t_match = re.search(r"<title>(.*?)</title>", raw, re.I | re.S)
        title = t_match.group(1).lower() if t_match else ""

        # Desc
        d_match = re.search(r'<meta\s+[^>]*name=["\']description["\'][^>]*content=["\'](.*?)["\']', raw, re.I)
        if not d_match:
            d_match = re.search(r'<meta\s+[^>]*content=["\'](.*?)["\'][^>]*name=["\']description["\']', raw, re.I)
        desc = d_match.group(1).lower() if d_match else ""

        # Meta Keywords tag
        k_match = re.search(r'<meta\s+[^>]*name=["\']keywords["\'][^>]*content=["\'](.*?)["\']', raw, re.I)
        meta_kw = k_match.group(1).lower() if k_match else ""

        # Headings
        h_matches = re.findall(r"<h[1-3][^>]*>(.*?)</h[1-3]>", raw, re.I | re.S)
        headings = " ".join([re.sub(r"<[^>]+>", " ", h) for h in h_matches]).lower()

        # Schema JSON-LD
        s_matches = re.findall(r'<script\s+type=["\']application/ld\+json["\']>(.*?)</script>', raw, re.I | re.S)
        schema_text = " ".join(s_matches).lower()

        # Visible Body
        body_clean = re.sub(r"<script.*?</script>", " ", raw, flags=re.S)
        body_clean = re.sub(r"<style.*?</style>", " ", body_clean, flags=re.S)
        body_clean = re.sub(r"<meta.*?>", " ", body_clean, flags=re.S)
        body_clean = re.sub(r"<title.*?</title>", " ", body_clean, flags=re.S)
        body_clean = re.sub(r"<!--.*?-->", " ", body_clean, flags=re.S)
        body_text = re.sub(r"<[^>]+>", " ", body_clean).lower()
        # normalize whitespace
        body_text = " ".join(body_text.split())

        page_data = {"page": p, "kw_data": {}}
        for kw in KEYWORDS:
            in_title = kw in title
            in_desc = kw in desc
            in_meta_kw = kw in meta_kw
            in_head = kw in headings
            in_schema = kw in schema_text
            in_body_count = len(re.findall(re.escape(kw), body_text))

            if in_title or in_desc or in_head or in_schema or in_meta_kw or in_body_count > 0:
                page_data["kw_data"][kw] = {
                    "title": in_title,
                    "desc": in_desc,
                    "heading": in_head,
                    "body_count": in_body_count,
                    "schema": in_schema,
                    "meta_tag_only": (in_meta_kw and not in_title and not in_desc and not in_head and not in_schema and in_body_count == 0)
                }
        matrix.append(page_data)

    print("=" * 90)
    print("SUSANCARRIER.COM - DETAILED KEYWORD SEO AUDIT")
    print("=" * 90)
    for p in matrix:
        print(f"\nPAGE: {p['page']}")
        print(f"{'Keyword':<32} | {'Title':<6} | {'Desc':<6} | {'H1-H3':<6} | {'Body Count':<11} | {'Schema':<7} | {'Meta-Only':<9}")
        print("-" * 90)
        for kw, val in p["kw_data"].items():
            t_str = "YES" if val["title"] else "-"
            d_str = "YES" if val["desc"] else "-"
            h_str = "YES" if val["heading"] else "-"
            s_str = "YES" if val["schema"] else "-"
            m_str = "WARN" if val["meta_tag_only"] else "NO"
            print(f"{kw:<32} | {t_str:<6} | {d_str:<6} | {h_str:<6} | {val['body_count']:<11} | {s_str:<7} | {m_str:<9}")

    report_file = os.path.join(WORKSPACE, "logs", "keyword_seo_report.json")
    with open(report_file, "w", encoding="utf-8") as f:
        json.dump(matrix, f, indent=2)
    print(f"\n[+] Keyword report saved to {report_file}")

if __name__ == "__main__":
    analyze_keywords()

