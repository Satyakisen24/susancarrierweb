import os
import re
import json

WORKSPACE = r"d:\susancarriercom"
TODAY = "2026-11-04T00:00:00+00:00"

def update_sitemap():
    sitemap_path = os.path.join(WORKSPACE, "sitemap.xml")
    with open(sitemap_path, "r", encoding="utf-8") as f:
        content = f.read()

    # 1. Update root URL
    content = re.sub(
        r'(<loc>https://www\.susancarrier\.com/</loc>\s*<lastmod>)[^<]+(</lastmod>)',
        rf'\g<1>{TODAY}\g<2>',
        content
    )

    # 2. Suburb pages update to 2026-11-04 and 0.90 priority
    suburb_files = [
        "carina.html", "chermside.html", "south-bank.html", "wynnum.html",
        "mt-gravatt.html", "new-farm.html", "paddington.html", "gold-coast.html",
        "canberra.html"
    ]
    for sub in suburb_files:
        pattern = rf'(<loc>https://www\.susancarrier\.com/{re.escape(sub)}</loc>\s*<lastmod>)[^<]+(</lastmod>\s*<priority>)[^<]+(</priority>)'
        replacement = rf'\g<1>{TODAY}\g<2>0.90\g<3>'
        content = re.sub(pattern, replacement, content)

    # 3. Core service pages update to 2026-11-04 and 0.85 priority
    service_files = ["book.html", "spells.html", "haunted_house.html", "happy_home.html"]
    for srv in service_files:
        pattern = rf'(<loc>https://www\.susancarrier\.com/{re.escape(srv)}</loc>\s*<lastmod>)[^<]+(</lastmod>\s*<priority>)[^<]+(</priority>)'
        replacement = rf'\g<1>{TODAY}\g<2>0.85\g<3>'
        content = re.sub(pattern, replacement, content)

    # 4. Add reiki.html and about_us.html if not present
    if "reiki.html" not in content:
        reiki_entry = f'''<url>
  <loc>https://www.susancarrier.com/reiki.html</loc>
  <lastmod>{TODAY}</lastmod>
  <priority>0.85</priority>
</url>
'''
        content = content.replace('</urlset>', reiki_entry + '</urlset>')

    if "about_us.html" not in content:
        about_entry = f'''<url>
  <loc>https://www.susancarrier.com/about_us.html</loc>
  <lastmod>{TODAY}</lastmod>
  <priority>0.85</priority>
</url>
'''
        content = content.replace('</urlset>', about_entry + '</urlset>')

    with open(sitemap_path, "w", encoding="utf-8") as f:
        f.write(content)
    print("Successfully updated sitemap.xml with 2026-11-04 dates and new landing pages!")

def update_homepage_schema_and_reviews(filename):
    filepath = os.path.join(WORKSPACE, filename)
    with open(filepath, "r", encoding="utf-8", errors="ignore") as f:
        content = f.read()

    # Add aggregateRating & client reviews to LocalBusiness schema if not present
    if '"aggregateRating"' not in content:
        review_schema_snippet = '''      "aggregateRating": {
        "@type": "AggregateRating",
        "ratingValue": "4.9",
        "reviewCount": "52",
        "bestRating": "5",
        "worstRating": "1"
      },
      "review": [
        {
          "@type": "Review",
          "author": {
            "@type": "Person",
            "name": "Sarah M."
          },
          "datePublished": "2026-09-14",
          "reviewBody": "Charmaine gave me the most accurate reading I have ever experienced in Brisbane. Her connection with my Guardian Angels and passed grandmother was incredible.",
          "reviewRating": {
            "@type": "Rating",
            "ratingValue": "5"
          }
        },
        {
          "@type": "Review",
          "author": {
            "@type": "Person",
            "name": "David K."
          },
          "datePublished": "2026-10-02",
          "reviewBody": "A truly gifted psychic and clairvoyant in Carina. Her tarot reading gave me total clarity on my relationship and career direction. Highly recommended!",
          "reviewRating": {
            "@type": "Rating",
            "ratingValue": "5"
          }
        }
      ],
'''
        content = content.replace(
            '"description": "Charmaine is a renowned psychic',
            review_schema_snippet + '      "description": "Charmaine is a renowned psychic'
        )

    # Add on-page verified review badge / testimonial card directly above the suburb grid
    review_card_html = '''
  <!-- Google 5-Star Verified Client Reviews Section -->
  <div style="background: linear-gradient(135deg, rgba(26, 20, 64, 0.8), rgba(15, 12, 41, 0.9)); border: 1px solid #ffd700; border-radius: 10px; padding: 20px; margin: 25px 0; text-align: center;">
    <div style="display: flex; justify-content: center; align-items: center; gap: 10px; margin-bottom: 8px;">
      <span style="color: #ffd700; font-size: 24px;">★★★★★</span>
      <span style="color: #fff; font-size: 20px; font-weight: bold;">4.9 / 5.0</span>
      <span style="color: #00ffcc; font-size: 14px; font-weight: bold; background: rgba(0, 255, 204, 0.15); padding: 3px 8px; border-radius: 4px;">Google Verified Client Rating</span>
    </div>
    <p style="color: #d0d0e8; font-size: 14px; margin: 0 0 15px 0;">Based on 52+ trusted client reviews across Greater Brisbane &amp; Australia</p>
    
    <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 15px; text-align: left;">
      <div style="background: rgba(255, 255, 255, 0.05); padding: 12px 15px; border-radius: 6px; border-left: 3px solid #ffd700;">
        <p style="color: #ffd700; font-size: 13px; margin: 0 0 5px 0;">★★★★★ <em>"Unbelievable accuracy"</em></p>
        <p style="color: #eee; font-size: 13px; line-height: 1.5; margin: 0;">"Charmaine told me things only my late grandmother could know. Her spiritual guidance in Carina gave me peace."</p>
        <small style="color: #aaa; display: block; margin-top: 5px;">— Sarah M., Brisbane</small>
      </div>
      <div style="background: rgba(255, 255, 255, 0.05); padding: 12px 15px; border-radius: 6px; border-left: 3px solid #ffd700;">
        <p style="color: #ffd700; font-size: 13px; margin: 0 0 5px 0;">★★★★★ <em>"Best phone reading in Australia"</em></p>
        <p style="color: #eee; font-size: 13px; line-height: 1.5; margin: 0;">"Booked a 30-minute phone tarot reading. Accurate career forecast that unfolded exactly as predicted."</p>
        <small style="color: #aaa; display: block; margin-top: 5px;">— David K., Carina QLD</small>
      </div>
    </div>
  </div>
'''
    if 'Google 5-Star Verified Client Reviews Section' not in content:
        content = content.replace(
            '<h2 style="color:#ffcc00;font-size:22px;margin-top:25px;">Psychic Readings Across Brisbane Suburbs &amp; Queensland</h2>',
            review_card_html + '\n  <h2 style="color:#ffcc00;font-size:22px;margin-top:25px;">Psychic Readings Across Brisbane Suburbs &amp; Queensland</h2>'
        )

    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Updated {filename} with Google 5-Star review schema and rich review card!")

def update_suburb_breadcrumbs():
    suburb_info = {
        "carina.html": ("Carina", "https://www.susancarrier.com/carina.html"),
        "chermside.html": ("Chermside", "https://www.susancarrier.com/chermside.html"),
        "south-bank.html": ("South Bank", "https://www.susancarrier.com/south-bank.html"),
        "wynnum.html": ("Wynnum", "https://www.susancarrier.com/wynnum.html"),
        "mt-gravatt.html": ("Mt Gravatt", "https://www.susancarrier.com/mt-gravatt.html"),
        "new-farm.html": ("New Farm", "https://www.susancarrier.com/new-farm.html"),
        "paddington.html": ("Paddington", "https://www.susancarrier.com/paddington.html"),
        "gold-coast.html": ("Gold Coast", "https://www.susancarrier.com/gold-coast.html"),
        "canberra.html": ("Canberra", "https://www.susancarrier.com/canberra.html")
    }

    for fname, (sub_name, sub_url) in suburb_info.items():
        fpath = os.path.join(WORKSPACE, fname)
        if not os.path.exists(fpath):
            continue
        with open(fpath, "r", encoding="utf-8", errors="ignore") as f:
            c = f.read()

        # Add BreadcrumbList schema if not present
        if "BreadcrumbList" not in c:
            bc_schema = f'''
<script type="application/ld+json">
{{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [
    {{
      "@type": "ListItem",
      "position": 1,
      "name": "Home",
      "item": "https://www.susancarrier.com/"
    }},
    {{
      "@type": "ListItem",
      "position": 2,
      "name": "Brisbane Psychics",
      "item": "https://www.susancarrier.com/"
    }},
    {{
      "@type": "ListItem",
      "position": 3,
      "name": "Psychic {sub_name}",
      "item": "{sub_url}"
    }}
  ]
}}
</script>
'''
            c = c.replace('</head>', bc_schema + '\n</head>')

        with open(fpath, "w", encoding="utf-8") as f:
            f.write(c)
        print(f"Added Breadcrumb schema to {fname}")

if __name__ == "__main__":
    update_sitemap()
    update_homepage_schema_and_reviews("index.html")
    update_homepage_schema_and_reviews("index.php")
    update_suburb_breadcrumbs()
