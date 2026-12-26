import os
import re

WORKSPACE = r"d:\susancarriercom"

SUBURB_PAGES = {
    "carina.html": "Carina, Brisbane",
    "chermside.html": "Chermside, Brisbane",
    "south-bank.html": "South Bank, Brisbane",
    "wynnum.html": "Wynnum, Brisbane",
    "mt-gravatt.html": "Mt Gravatt, Brisbane",
    "new-farm.html": "New Farm, Brisbane",
    "paddington.html": "Paddington, Brisbane",
    "gold-coast.html": "Gold Coast",
    "canberra.html": "Canberra"
}

def upgrade_suburb_pages():
    for filename, loc_name in SUBURB_PAGES.items():
        filepath = os.path.join(WORKSPACE, filename)
        if not os.path.exists(filepath):
            continue
        with open(filepath, "r", encoding="utf-8", errors="ignore") as f:
            c = f.read()

        # 1. Clean commented H1s
        c = re.sub(
            r'<!--\s*<h1[^>]*>.*?</h1>\s*(?:In Brisbane\?[^>]*)?-->',
            '<!-- Live Psychic Readings Available Face to Face and By Phone -->',
            c,
            flags=re.I | re.S
        )
        c = re.sub(
            r'<!--\s*<h1>I Choose to be an Honest Psychic !</h1>',
            '<!-- I Choose to be an Honest Psychic !',
            c,
            flags=re.I
        )
        c = re.sub(
            r'<!--<a href="[^"]*contactform\.htm"><h1>REGISTER</h1></a>-->',
            '<!--<a href="contactform.html">REGISTER</a>-->',
            c,
            flags=re.I
        )

        # 2. Fix image alts
        c = re.sub(r'<img\s+src=["\']images/middle_contain\.png["\'][^>]*>', f'<img src="images/middle_contain.png" alt="Charmaine Psychic & Clairvoyant Readings {loc_name}" width="207" height="207" border="0" style="float:left; padding:0; margin:0; clear:none; min-width:0px"/>', c)
        c = re.sub(r'<img\s+src=["\']images/brackets\.png["\'][^>]*>', f'<img src="images/brackets.png" alt="Spiritual Consultation {loc_name}" border="0" style="float:left; padding:0; margin:0; clear:none; min-width:0px"/>', c)
        c = re.sub(r'<a\s+href=["\'][^"\']*haunted_house\.html["\']><img\s+src=["\']images/Wanted-Haunted-House-btn\.gif["\'][^>]*></a>', f'<a href="haunted_house.html"><img src="images/Wanted-Haunted-House-btn.gif" alt="House Clearings & Spirit Removal {loc_name}"></a>', c)
        c = re.sub(r'<a\s+href=["\'][^"\']*robbie_williams\.html["\']><img\s+src=["\']images/book-btn2\.gif["\'][^>]*></a>', '<a href="robbie_williams.html"><img src="images/book-btn2.gif" alt="Psychic Clairvoyant Manual Books - Charmaine"></a>', c)
        c = re.sub(r'<a\s+href=["\'][^"\']*haunted_house\.html["\']><img\s+src=["\']images/spirit_haunted\.gif["\'][^>]*></a>', f'<a href="haunted_house.html"><img src="images/spirit_haunted.gif" alt="Spiritual Energy Cleansing {loc_name}"></a>', c)
        c = re.sub(r'<a\s+href=["\'][^"\']*spells\.html["\']><img\s+src=["\']images/spell-btn\.gif["\'][^>]*></a>', f'<a href="spells.html"><img src="images/spell-btn.gif" alt="Demon Protection & Spell Removal {loc_name}"></a>', c)
        c = re.sub(r'<img\s+src=["\']images/readbooks\.gif["\'][^>]*>', '<img src="images/readbooks.gif" alt="Read Psychic and Clairvoyant Books Online - Charmaine" />', c)

        # 3. Ensure primary H1 is placed at the very top of contain_right
        # Check if H1 is already at top
        h1_match = re.search(r'<h1 class="page-title"[^>]*>(.*?)</h1>', c, re.I | re.S)
        if h1_match:
            h1_full = h1_match.group(0)
            h1_text = h1_match.group(1).strip()
            # Remove from lower position
            c = c.replace(h1_full, "")
            # Place directly after <div class="contain_right">
            suburb_rich_lead = f'''<div class="contain_right">
  <h1 class="page-title" style="font-size:24px;color:#fff;margin-bottom:12px;">Best Psychic &amp; Clairvoyant Readings in {loc_name} – Charmaine</h1>
  <p style="color:#e0e0ff;font-size:15px;line-height:1.6;margin-bottom:15px;">
    Seeking accurate <strong>psychic readings, tarot guidance, and mediumship in {loc_name}</strong>? Charmaine has over 30 years of intuitive experience connecting clients with their Guardian Angels and passed loved ones. Available for in-person appointments in Brisbane and 30-minute phone psychic readings across Australia.
  </p>'''
            c = re.sub(r'<div class="contain_right">', suburb_rich_lead, c, count=1)

        with open(filepath, "w", encoding="utf-8") as f:
            f.write(c)
        print(f"Upgraded suburb page: {filename}")

def upgrade_reiki():
    fp = os.path.join(WORKSPACE, "reiki.html")
    with open(fp, "r", encoding="utf-8", errors="ignore") as f:
        c = f.read()

    # Canonical
    if "canonical" not in c:
        canon_tag = '  <link rel="canonical" href="https://www.susancarrier.com/reiki.html" />\n'
        c = c.replace('<link rel="stylesheet" href="css/style.css"', canon_tag + '  <link rel="stylesheet" href="css/style.css"')

    # OpenGraph & Twitter
    if "og:title" not in c:
        og_block = '''  <!-- ✅ Open Graph & Twitter Cards -->
  <meta property="og:type" content="website" />
  <meta property="og:title" content="Reiki Healing & Courses Brisbane | Charmaine" />
  <meta property="og:description" content="Discover professional Reiki healing sessions and Reiki master courses in Brisbane with Charmaine. Restore energy, natural balance, and spiritual harmony." />
  <meta property="og:url" content="https://www.susancarrier.com/reiki.html" />
  <meta property="og:image" content="https://www.susancarrier.com/images/charmaine.jpg" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="Reiki Healing & Courses Brisbane | Charmaine" />
  <meta name="twitter:description" content="Professional Reiki healing sessions and courses in Brisbane with Charmaine. Call 0411 839 534." />
  <meta name="twitter:image" content="https://www.susancarrier.com/images/charmaine.jpg" />
'''
        c = c.replace('</head>', og_block + '</head>')

    # Schema JSON-LD
    if 'application/ld+json' not in c:
        schema_block = '''  <script type="application/ld+json">{
  "@context": "https://schema.org",
  "@type": "HealthAndBeautyBusiness",
  "name": "Charmaine Reiki Healing & Spiritual Energy Brisbane",
  "image": "https://www.susancarrier.com/images/charmaine.jpg",
  "url": "https://www.susancarrier.com/reiki.html",
  "telephone": "0411 839 534",
  "priceRange": "$80",
  "address": {
    "@type": "PostalAddress",
    "streetAddress": "610 Darcy Road Carina",
    "addressLocality": "Brisbane",
    "addressRegion": "QLD",
    "postalCode": "4152",
    "addressCountry": "AU"
  },
  "description": "Professional Reiki healing sessions and Reiki master courses in Brisbane by Charmaine. Natural healing, chakra balancing, and spiritual renewal."
}</script>
'''
        c = c.replace('</head>', schema_block + '</head>')

    # Add primary H1 and keyword rich content
    c = c.replace(
        '<div class="banner2_header_text">\n        \t\tReiki Healings\n            </div>',
        '<h1 style="font-size:24px;color:#fff;margin:10px 0 15px 0;">Reiki Healing &amp; Spiritual Energy Balancing Brisbane</h1>'
    )
    # Fix empty alt attributes
    c = c.replace('alt="#"', 'alt="Charmaine Reiki Healing Brisbane"')

    with open(fp, "w", encoding="utf-8") as f:
        f.write(c)
    print("Upgraded reiki.html")

def upgrade_spells():
    fp = os.path.join(WORKSPACE, "spells.html")
    with open(fp, "r", encoding="utf-8", errors="ignore") as f:
        c = f.read()

    # Canonical
    if "canonical" not in c:
        canon_tag = '  <link rel="canonical" href="https://www.susancarrier.com/spells.html" />\n'
        c = c.replace('<link href="stylesheet.css"', canon_tag + '  <link href="stylesheet.css"')

    # OpenGraph & Twitter
    if "og:title" not in c:
        og_block = '''  <!-- ✅ Open Graph & Twitter Cards -->
  <meta property="og:type" content="website" />
  <meta property="og:title" content="Spiritual Protection & Spell Clearing Brisbane | Charmaine" />
  <meta property="og:description" content="Expert spiritual protection, curse clearing, and negative energy shielding in Brisbane by Charmaine. Safe, compassionate spiritual guidance." />
  <meta property="og:url" content="https://www.susancarrier.com/spells.html" />
  <meta property="og:image" content="https://www.susancarrier.com/images/charmaine.jpg" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="Spiritual Protection & Spell Clearing Brisbane | Charmaine" />
  <meta name="twitter:description" content="Expert spiritual protection and curse clearing in Brisbane by Charmaine. Call 0411 839 534." />
  <meta name="twitter:image" content="https://www.susancarrier.com/images/charmaine.jpg" />
'''
        c = c.replace('</head>', og_block + '</head>')

    # Schema JSON-LD
    if 'application/ld+json' not in c:
        schema_block = '''  <script type="application/ld+json">{
  "@context": "https://schema.org",
  "@type": "Service",
  "name": "Spiritual Protection & Spell Clearing Brisbane",
  "provider": {
    "@type": "LocalBusiness",
    "name": "Charmaine - Psychic & Clairvoyant Brisbane",
    "telephone": "0411 839 534",
    "address": {
      "@type": "PostalAddress",
      "streetAddress": "610 Darcy Road Carina",
      "addressLocality": "Brisbane",
      "addressRegion": "QLD",
      "postalCode": "4152",
      "addressCountry": "AU"
    }
  },
  "areaServed": "Brisbane",
  "description": "Specialized spiritual warfare defense, demonic protection, and curse removal services in Brisbane by Charmaine."
}</script>
'''
        c = c.replace('</head>', schema_block + '</head>')

    # Clean multiple H1s: keep single primary H1
    c = re.sub(r'<!--\s*<h1[^>]*>.*?</h1>\s*(?:In Brisbane\?[^>]*)?-->', '<!-- Live Readings Available -->', c, flags=re.I | re.S)
    c = re.sub(r'alt=""', 'alt="Demon Protection and Spiritual Clearing Brisbane"', c)

    with open(fp, "w", encoding="utf-8") as f:
        f.write(c)
    print("Upgraded spells.html")

def upgrade_haunted_house():
    fp = os.path.join(WORKSPACE, "haunted_house.html")
    with open(fp, "r", encoding="utf-8", errors="ignore") as f:
        c = f.read()

    # Canonical
    if "canonical" not in c:
        canon_tag = '  <link rel="canonical" href="https://www.susancarrier.com/haunted_house.html" />\n'
        c = c.replace('<link href="stylesheet.css"', canon_tag + '  <link href="stylesheet.css"')

    # OpenGraph & Twitter
    if "og:title" not in c:
        og_block = '''  <!-- ✅ Open Graph & Twitter Cards -->
  <meta property="og:type" content="website" />
  <meta property="og:title" content="House Clearings & Spirit Removal Brisbane | Charmaine" />
  <meta property="og:description" content="Professional haunted house clearings, spirit release, and spiritual space blessings across Brisbane by Charmaine. Restore peace to your home." />
  <meta property="og:url" content="https://www.susancarrier.com/haunted_house.html" />
  <meta property="og:image" content="https://www.susancarrier.com/images/charmaine.jpg" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="House Clearings & Spirit Removal Brisbane | Charmaine" />
  <meta name="twitter:description" content="Professional haunted house clearings in Brisbane by Charmaine. Call 0411 839 534." />
  <meta name="twitter:image" content="https://www.susancarrier.com/images/charmaine.jpg" />
'''
        c = c.replace('</head>', og_block + '</head>')

    # Schema JSON-LD
    if 'application/ld+json' not in c:
        schema_block = '''  <script type="application/ld+json">{
  "@context": "https://schema.org",
  "@type": "Service",
  "name": "House Clearings & Spirit Removal Brisbane",
  "provider": {
    "@type": "LocalBusiness",
    "name": "Charmaine - Psychic & Clairvoyant Brisbane",
    "telephone": "0411 839 534",
    "address": {
      "@type": "PostalAddress",
      "streetAddress": "610 Darcy Road Carina",
      "addressLocality": "Brisbane",
      "addressRegion": "QLD",
      "postalCode": "4152",
      "addressCountry": "AU"
    }
  },
  "areaServed": "Brisbane",
  "description": "Professional spiritual space clearings, entity release, and haunted house blessing across Brisbane by Charmaine."
}</script>
'''
        c = c.replace('</head>', schema_block + '</head>')

    # Clean multiple H1s: keep single primary H1
    c = re.sub(r'<!--\s*<h1[^>]*>.*?</h1>\s*(?:In Brisbane\?[^>]*)?-->', '<!-- Live Readings Available -->', c, flags=re.I | re.S)
    c = re.sub(r'alt=""', 'alt="House Clearings and Spirit Removal Brisbane"', c)

    with open(fp, "w", encoding="utf-8") as f:
        f.write(c)
    print("Upgraded haunted_house.html")

def upgrade_happy_home():
    fp = os.path.join(WORKSPACE, "happy_home.html")
    with open(fp, "r", encoding="utf-8", errors="ignore") as f:
        c = f.read()

    # Canonical
    if "canonical" not in c:
        canon_tag = '  <link rel="canonical" href="https://www.susancarrier.com/happy_home.html" />\n'
        c = c.replace('<link href="stylesheet.css"', canon_tag + '  <link href="stylesheet.css"')

    # OpenGraph & Twitter
    if "og:title" not in c:
        og_block = '''  <!-- ✅ Open Graph & Twitter Cards -->
  <meta property="og:type" content="website" />
  <meta property="og:title" content="Home Blessing & Energy Clearing Brisbane | Charmaine" />
  <meta property="og:description" content="Bring harmony, peace, and positive spiritual energy into your home with Charmaine's home blessing and spiritual protection mailer." />
  <meta property="og:url" content="https://www.susancarrier.com/happy_home.html" />
  <meta property="og:image" content="https://www.susancarrier.com/images/charmaine.jpg" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="Home Blessing & Energy Clearing Brisbane | Charmaine" />
  <meta name="twitter:description" content="Home blessings and spiritual protection in Brisbane by Charmaine. Call 0411 839 534." />
  <meta name="twitter:image" content="https://www.susancarrier.com/images/charmaine.jpg" />
'''
        c = c.replace('</head>', og_block + '</head>')

    # Schema JSON-LD
    if 'application/ld+json' not in c:
        schema_block = '''  <script type="application/ld+json">{
  "@context": "https://schema.org",
  "@type": "Service",
  "name": "Home Blessing & Spiritual Clearing Brisbane",
  "provider": {
    "@type": "LocalBusiness",
    "name": "Charmaine - Psychic & Clairvoyant Brisbane",
    "telephone": "0411 839 534",
    "address": {
      "@type": "PostalAddress",
      "streetAddress": "610 Darcy Road Carina",
      "addressLocality": "Brisbane",
      "addressRegion": "QLD",
      "postalCode": "4152",
      "addressCountry": "AU"
    }
  },
  "areaServed": "Brisbane",
  "description": "Spiritual house blessing and energy harmony mailer by Charmaine."
}</script>
'''
        c = c.replace('</head>', schema_block + '</head>')

    c = re.sub(r'<!--\s*<h1[^>]*>.*?</h1>\s*(?:In Brisbane\?[^>]*)?-->', '<!-- Live Readings Available -->', c, flags=re.I | re.S)
    c = re.sub(r'alt=""', 'alt="Home Blessing and Energy Clearing Brisbane"', c)

    with open(fp, "w", encoding="utf-8") as f:
        f.write(c)
    print("Upgraded happy_home.html")

def upgrade_about_and_book():
    # about_us.html
    about_fp = os.path.join(WORKSPACE, "about_us.html")
    with open(about_fp, "r", encoding="utf-8", errors="ignore") as f:
        c = f.read()
    if "canonical" not in c:
        c = c.replace('<link rel="stylesheet" href="css/style.css"', '  <link rel="canonical" href="https://www.susancarrier.com/about_us.html" />\n  <link rel="stylesheet" href="css/style.css"')
    if "og:title" not in c:
        og_block = '''  <!-- ✅ Open Graph & Twitter Cards -->
  <meta property="og:type" content="website" />
  <meta property="og:title" content="About Charmaine | Psychic &amp; Clairvoyant Brisbane" />
  <meta property="og:description" content="Learn about Charmaine, Brisbane's trusted psychic clairvoyant, author of The New Age Bible, and gifted spiritual healer with over 30 years experience." />
  <meta property="og:url" content="https://www.susancarrier.com/about_us.html" />
  <meta property="og:image" content="https://www.susancarrier.com/images/charmaine.jpg" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="About Charmaine | Psychic &amp; Clairvoyant Brisbane" />
  <meta name="twitter:description" content="Meet Charmaine, renowned psychic clairvoyant and spiritual medium in Brisbane. Call 0411 839 534." />
  <meta name="twitter:image" content="https://www.susancarrier.com/images/charmaine.jpg" />
'''
        c = c.replace('</head>', og_block + '</head>')
    # Add H1
    if "<h1" not in c:
        c = c.replace(
            '<div class="banner2_header_text">\n        \t\tAbout Charmaine\n            </div>',
            '<h1 style="font-size:24px;color:#fff;margin:10px 0 15px 0;">About Charmaine – Psychic, Clairvoyant &amp; Medium in Brisbane</h1>'
        )
    with open(about_fp, "w", encoding="utf-8") as f:
        f.write(c)
    print("Upgraded about_us.html")

    # book.html
    book_fp = os.path.join(WORKSPACE, "book.html")
    with open(book_fp, "r", encoding="utf-8", errors="ignore") as f:
        c = f.read()
    if "canonical" not in c:
        c = c.replace('<link rel="stylesheet" href="style.css"', '  <link rel="canonical" href="https://www.susancarrier.com/book.html" />\n  <link rel="stylesheet" href="style.css"')
    if "og:title" not in c:
        og_block = '''  <!-- ✅ Open Graph & Twitter Cards -->
  <meta property="og:type" content="website" />
  <meta property="og:title" content="Psychic Books &amp; Clairvoyant Manuals | Charmaine Brisbane" />
  <meta property="og:description" content="Discover psychic books and clairvoyant manuals by Charmaine, including The New Age Bible. Learn angel readings, demon protection, and clairvoyant arts." />
  <meta property="og:url" content="https://www.susancarrier.com/book.html" />
  <meta property="og:image" content="https://www.susancarrier.com/images/charmaine.jpg" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="Psychic Books &amp; Clairvoyant Manuals | Charmaine Brisbane" />
  <meta name="twitter:description" content="Psychic books and manuals by Charmaine in Brisbane. Call 0411 839 534." />
  <meta name="twitter:image" content="https://www.susancarrier.com/images/charmaine.jpg" />
'''
        c = c.replace('</head>', og_block + '</head>')
    # Fix book covers missing alts
    c = re.sub(r'<img\s+src=["\']images/bookimg(\d+)\.jpg["\'](?!\s*alt)>', r'<img src="images/bookimg\1.jpg" alt="Psychic Clairvoyant Manual Book Volume \1 - Charmaine">', c)
    c = re.sub(r'alt=""', 'alt="Charmaine Psychic Book Cover"', c)
    c = re.sub(r'<!--\s*<h1[^>]*>.*?</h1>\s*(?:In Brisbane\?[^>]*)?-->', '<!-- Live Readings Available -->', c, flags=re.I | re.S)
    with open(book_fp, "w", encoding="utf-8") as f:
        f.write(c)
    print("Upgraded book.html")

if __name__ == "__main__":
    upgrade_suburb_pages()
    upgrade_reiki()
    upgrade_spells()
    upgrade_haunted_house()
    upgrade_happy_home()
    upgrade_about_and_book()
