import os
import re

WORKSPACE = r"d:\susancarriercom"

def cleanup():
    # 1. Update index.html and index.php title
    for p in ["index.html", "index.php"]:
        fp = os.path.join(WORKSPACE, p)
        if os.path.exists(fp):
            with open(fp, "r", encoding="utf-8", errors="ignore") as f:
                c = f.read()
            c = re.sub(
                r'<title>.*?</title>',
                '<title>Best Psychic Brisbane | Clairvoyant, Tarot & Medium Readings</title>',
                c,
                flags=re.I | re.S
            )
            # Remove any residual commented h1s
            c = c.replace('<h1>LIVE PSYCHIC READINGS', '<div class="promo-text">LIVE PSYCHIC READINGS')
            c = c.replace('</h1>', '</div>') if 'promo-text' in c else c
            # Fix single h1 on page-title
            c = re.sub(
                r'<h1 class="page-title"[^>]*>.*?</h1>',
                '<h1 class="page-title" style="font-size:26px;color:#fff;margin-bottom:15px;">Trusted Psychic &amp; Clairvoyant in Brisbane – Charmaine</h1>',
                c,
                flags=re.I | re.S
            )
            with open(fp, "w", encoding="utf-8") as f:
                f.write(c)
            print(f"Cleaned title and H1 on {p}")

    # 2. In all core files, replace <h1>REGISTER</h1> in footer
    core_pages = [
        "index.html", "index.php", "carina.html", "chermside.html",
        "south-bank.html", "wynnum.html", "mt-gravatt.html", "new-farm.html",
        "paddington.html", "gold-coast.html", "canberra.html", "about_us.html",
        "book.html", "reiki.html", "spells.html", "haunted_house.html", "happy_home.html"
    ]

    for p in core_pages:
        fp = os.path.join(WORKSPACE, p)
        if not os.path.exists(fp):
            continue
        with open(fp, "r", encoding="utf-8", errors="ignore") as f:
            c = f.read()

        # Replace footer REGISTER h1
        c = re.sub(
            r'<h1>REGISTER</h1>',
            '<span style="font-size:20px;font-weight:bold;color:#fff;">REGISTER</span>',
            c,
            flags=re.I
        )

        # Replace commented out LIVE PSYCHIC READINGS h1
        c = re.sub(
            r'<h1>LIVE PSYCHIC READINGS[^<]*</h1>',
            '<span class="promo-title">LIVE PSYCHIC READINGS</span>',
            c,
            flags=re.I
        )

        # Replace commented out I Choose to be an Honest Psychic
        c = re.sub(
            r'<h1>I Choose to be an Honest Psychic[^<]*</h1>',
            '<span class="honest-psychic-title">I Choose to be an Honest Psychic</span>',
            c,
            flags=re.I
        )

        with open(fp, "w", encoding="utf-8") as f:
            f.write(c)

    # 3. Fix about_us.html H1
    about_fp = os.path.join(WORKSPACE, "about_us.html")
    if os.path.exists(about_fp):
        with open(about_fp, "r", encoding="utf-8", errors="ignore") as f:
            c = f.read()
        c = re.sub(
            r'<div class="banner2_header_text">\s*ABOUT CHARMAINE\s*</div>',
            '<h1 style="font-size:24px;color:#fff;margin:10px 0 15px 0;">About Charmaine – Psychic, Clairvoyant &amp; Medium in Brisbane</h1>',
            c,
            flags=re.I
        )
        with open(about_fp, "w", encoding="utf-8") as f:
            f.write(c)
        print("Fixed H1 on about_us.html")

    # 4. Fix book.html Canonical and H1 and Image Alts
    book_fp = os.path.join(WORKSPACE, "book.html")
    if os.path.exists(book_fp):
        with open(book_fp, "r", encoding="utf-8", errors="ignore") as f:
            c = f.read()
        if "canonical" not in c:
            c = c.replace(
                '<link href="stylesheet.css"',
                '  <link rel="canonical" href="https://www.susancarrier.com/book.html" />\n  <link href="stylesheet.css"'
            )
        c = re.sub(
            r'<h1>BOOKS</h1>',
            '<h1 style="font-size:26px;color:#fff;margin-bottom:15px;">Psychic Books &amp; Clairvoyant Manuals by Charmaine</h1>',
            c,
            flags=re.I
        )
        # Fix all book image alts
        # <img src="images/bookimg(\d+).jpg" style="width:100%" /> or similar
        c = re.sub(
            r'<img\s+src=["\']images/bookimg(\d+)\.jpg["\'][^>]*>',
            r'<img src="images/bookimg\1.jpg" alt="Psychic Clairvoyant Manual Book Volume \1 by Charmaine Brisbane" style="width:100%" />',
            c
        )
        with open(book_fp, "w", encoding="utf-8") as f:
            f.write(c)
        print("Fixed book.html canonical, H1, and alts")

    # 5. Fix spells.html and haunted_house.html image alts
    for sp in ["spells.html", "haunted_house.html", "happy_home.html"]:
        fp = os.path.join(WORKSPACE, sp)
        if os.path.exists(fp):
            with open(fp, "r", encoding="utf-8", errors="ignore") as f:
                c = f.read()
            c = re.sub(r'<img\s+src=["\']images/middle_contain\.png["\'][^>]*>', '<img src="images/middle_contain.png" alt="Charmaine Psychic Brisbane" width="207" height="207" border="0"/>', c)
            c = re.sub(r'<img\s+src=["\']images/brackets\.png["\'][^>]*>', '<img src="images/brackets.png" alt="Spiritual Consultation" border="0"/>', c)
            c = re.sub(r'<img\s+src=["\']images/special\.jpg["\'][^>]*>', '<img src="images/special.jpg" alt="Special Offer Psychic Readings" style="width:300px !important;height:auto !important;"/>', c)
            with open(fp, "w", encoding="utf-8") as f:
                f.write(c)

    print("Cleanup completed successfully!")

if __name__ == "__main__":
    cleanup()
