import os
import re

WORKSPACE = r"d:\susancarriercom"

def fix_all():
    # 1. Fix index.php closing H1 tag
    php_path = os.path.join(WORKSPACE, "index.php")
    with open(php_path, "r", encoding="utf-8", errors="ignore") as f:
        c = f.read()
    c = c.replace(
        '<h1 class="page-title" style="font-size:26px;color:#fff;margin-bottom:15px;">Trusted Psychic &amp; Clairvoyant in Brisbane – Charmaine</div>',
        '<h1 class="page-title" style="font-size:26px;color:#fff;margin-bottom:15px;">Trusted Psychic &amp; Clairvoyant in Brisbane – Charmaine</h1>'
    )
    with open(php_path, "w", encoding="utf-8") as f:
        f.write(c)
    print("Fixed index.php H1 tag")

    # 2. Fix happy_home.html H1
    hh_path = os.path.join(WORKSPACE, "happy_home.html")
    with open(hh_path, "r", encoding="utf-8", errors="ignore") as f:
        c = f.read()
    if "<h1" not in c:
        c = c.replace(
            '<center><p style="font-size: 20px; padding: 20px; color: #000; background: #fff;">The Happy Home Mailer',
            '<h1 style="font-size:24px;color:#fff;margin:15px 0;text-align:center;">Home Blessing &amp; Spiritual Energy Clearing Brisbane</h1>\n<center><p style="font-size: 20px; padding: 20px; color: #000; background: #fff;">The Happy Home Mailer'
        )
    with open(hh_path, "w", encoding="utf-8") as f:
        f.write(c)
    print("Fixed happy_home.html H1 tag")

    # 3. Fix book.html missing image alts
    book_path = os.path.join(WORKSPACE, "book.html")
    with open(book_path, "r", encoding="utf-8", errors="ignore") as f:
        c = f.read()
    c = re.sub(r'<img\s+src=["\']images/JesusGod\.jpg["\'](?!\s*alt)[^>]*>', '<img src="images/JesusGod.jpg" alt="The New Age Bible Clairvoyant Manual Book Cover by Charmaine" />', c)
    c = re.sub(r'<img\s+src=["\']images/ebook3-cover\.jpg["\'](?!\s*alt)[^>]*>', '<img src="images/ebook3-cover.jpg" alt="The New Age Bible Story Book Series by Charmaine" />', c)
    c = re.sub(r'<img\s+src=["\']images/brochure\.jpg["\'][^>]*>', '<img src="images/brochure.jpg" alt="Charmaine Psychic Clairvoyant Manual Brochure" />', c)
    c = re.sub(r'<img\s+src=["\']images/download-btn\.gif["\'][^>]*>', '<img src="images/download-btn.gif" alt="Download Psychic Book Volume" />', c)
    c = re.sub(r'<img\s+src=["\']images/readbooks\.gif["\'][^>]*>', '<img src="images/readbooks.gif" alt="Read Psychic Books Online - Charmaine" />', c)
    
    # Generic replacement for any remaining img tags without alt attribute in book.html
    def add_alt_if_missing(match):
        img_tag = match.group(0)
        if 'alt=' not in img_tag.lower():
            return img_tag[:-1] + ' alt="Psychic Clairvoyant Manual Book - Charmaine Brisbane">'
        return img_tag
    c = re.sub(r'<img\s+[^>]+>', add_alt_if_missing, c)

    with open(book_path, "w", encoding="utf-8") as f:
        f.write(c)
    print("Fixed book.html missing alts")

    # 4. Fix spells.html and haunted_house.html remaining missing alts
    for page in ["spells.html", "haunted_house.html"]:
        p_path = os.path.join(WORKSPACE, page)
        with open(p_path, "r", encoding="utf-8", errors="ignore") as f:
            c = f.read()
        c = re.sub(r'<img\s+src=["\']images/readbooks\.gif["\'][^>]*>', '<img src="images/readbooks.gif" alt="Read Psychic and Clairvoyant Books Online" />', c)
        c = re.sub(r'<img\s+src=["\']images/logo\.png["\'][^>]*>', '<img src="images/logo.png" alt="Charmaine - Psychic & Clairvoyant Brisbane" />', c)
        with open(p_path, "w", encoding="utf-8") as f:
            f.write(c)
        print(f"Fixed alts on {page}")

if __name__ == "__main__":
    fix_all()
