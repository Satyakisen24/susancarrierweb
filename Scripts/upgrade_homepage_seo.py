import os
import re

WORKSPACE = r"d:\susancarriercom"

def upgrade_index(filename):
    filepath = os.path.join(WORKSPACE, filename)
    with open(filepath, "r", encoding="utf-8", errors="ignore") as f:
        content = f.read()

    # 1. Update Title and Meta Description if needed
    content = re.sub(
        r'<title>.*?</title>',
        '<title>Best Psychic Brisbane | Clairvoyant, Tarot & Medium Readings | Charmaine</title>',
        content,
        flags=re.I | re.S
    )
    content = re.sub(
        r'<meta\s+name=["\']description["\']\s+content=["\'].*?["\']\s*/?>',
        '<meta name="description" content="Accurate psychic, clairvoyant, tarot & medium readings in Brisbane by Charmaine. Trusted spirit guides, demon protection & house clearings. Call 0411 839 534." />',
        content,
        flags=re.I
    )

    # 2. Ensure Twitter card exists
    if 'name="twitter:card"' not in content and "name='twitter:card'" not in content:
        tw_block = '''  <!-- ✅ Twitter Card Meta Tags -->
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="Best Psychic Brisbane | Clairvoyant, Tarot & Medium Readings | Charmaine" />
  <meta name="twitter:description" content="Accurate psychic, clairvoyant, tarot & medium readings in Brisbane by Charmaine. Trusted spirit guides & demon protection. Call 0411 839 534." />
  <meta name="twitter:image" content="https://www.susancarrier.com/images/charmaine.jpg" />
'''
        content = content.replace('<link rel="stylesheet" href="style.css" />', tw_block + '\n  <link rel="stylesheet" href="style.css" />')

    # 3. Fix carousel image alts
    content = re.sub(r'<img\s+class=["\']mySlides["\']\s+src=["\']images/bookimg1\.jpg["\'][^>]*>', '<img class="mySlides" src="images/bookimg1.jpg" alt="The New Age Bible - Clairvoyant Manual Book by Charmaine" style="width:100%">', content)
    content = re.sub(r'<img\s+class=["\']mySlides["\']\s+src=["\']images/bookimg5\.jpg["\'][^>]*>', '<img class="mySlides" src="images/bookimg5.jpg" alt="Readings by Adam Lambert - Clairvoyant Manual" style="width:100%">', content)
    content = re.sub(r'<img\s+class=["\']mySlides["\']\s+src=["\']images/bookimg6\.jpg["\'][^>]*>', '<img class="mySlides" src="images/bookimg6.jpg" alt="Readings by Donald Trump - Clairvoyant Manual" style="width:100%">', content)
    content = re.sub(r'<img\s+class=["\']mySlides["\']\s+src=["\']images/bookimg8\.jpg["\'][^>]*>', '<img class="mySlides" src="images/bookimg8.jpg" alt="Readings by Kylie Monique - Clairvoyant Manual" style="width:100%">', content)
    content = re.sub(r'<img\s+class=["\']mySlides["\']\s+src=["\']images/bookimg4\.jpg["\'][^>]*>', '<img class="mySlides" src="images/bookimg4.jpg" alt="Readings by Oprah Winfrey - Clairvoyant Manual" style="width:100%">', content)
    content = re.sub(r'<img\s+class=["\']mySlides["\']\s+src=["\']images/bookimg2\.jpg["\'][^>]*>', '<img class="mySlides" src="images/bookimg2.jpg" alt="Readings by Arnold Schwarzenegger - Clairvoyant Manual" style="width:100%">', content)
    content = re.sub(r'<img\s+class=["\']mySlides["\']\s+src=["\']images/sliderimg4\.jpg["\'][^>]*>', '<img class="mySlides" src="images/sliderimg4.jpg" alt="Psychic Readings and Clairvoyant Books Collection" style="width:100%">', content)

    # 4. Fix readbooks alt
    content = re.sub(
        r'<a\s+href=["\'][^"\']*robbie_williams\.html["\']><img\s+src=["\']images/readbooks\.gif["\'][^>]*></a>',
        '<a href="robbie_williams.html"><img src="images/readbooks.gif" alt="Read Psychic and Clairvoyant Books Online - Charmaine Brisbane" /></a>',
        content,
        flags=re.I
    )

    # 5. Clean commented H1
    content = re.sub(
        r'<!--\s*<h1[^>]*>.*?</h1>\s*(?:In Brisbane\?[^>]*)?-->',
        '<!-- Live Psychic Readings Available Face to Face and By Phone Across Australia -->',
        content,
        flags=re.I | re.S
    )

    # 6. Fix middle buttons image alts
    content = re.sub(r'<img\s+src=["\']images/middle_contain\.png["\'][^>]*>', '<img src="images/middle_contain.png" alt="Charmaine Psychic & Clairvoyant Readings Brisbane" width="207" height="207" border="0" style="float:left; padding:0; margin:0; clear:none; min-width:0px"/>', content)
    content = re.sub(r'<img\s+src=["\']images/brackets\.png["\'][^>]*>', '<img src="images/brackets.png" alt="Spiritual Guidance Consultation Brisbane" border="0" style="float:left; padding:0; margin:0; clear:none; min-width:0px"/>', content)
    content = re.sub(r'<a\s+href=["\'][^"\']*haunted_house\.html["\']><img\s+src=["\']images/Wanted-Haunted-House-btn\.gif["\'][^>]*></a>', '<a href="haunted_house.html"><img src="images/Wanted-Haunted-House-btn.gif" alt="House Clearings & Spirit Removal Brisbane"></a>', content)
    content = re.sub(r'<a\s+href=["\'][^"\']*robbie_williams\.html["\']><img\s+src=["\']images/book-btn2\.gif["\'][^>]*></a>', '<a href="robbie_williams.html"><img src="images/book-btn2.gif" alt="Psychic Clairvoyant Manual Books - Charmaine"></a>', content)
    content = re.sub(r'<a\s+href=["\'][^"\']*haunted_house\.html["\']><img\s+src=["\']images/spirit_haunted\.gif["\'][^>]*></a>', '<a href="haunted_house.html"><img src="images/spirit_haunted.gif" alt="Spiritual Energy Cleansing Brisbane"></a>', content)
    content = re.sub(r'<a\s+href=["\'][^"\']*spells\.html["\']><img\s+src=["\']images/spell-btn\.gif["\'][^>]*></a>', '<a href="spells.html"><img src="images/spell-btn.gif" alt="Demon Protection & Spell Removal Brisbane"></a>', content)

    # 7. Add rich keyword service content in main column
    rich_services_html = '''
  <div style="background: rgba(255, 255, 255, 0.04); border: 1px solid rgba(212, 175, 55, 0.3); border-radius: 8px; padding: 20px; margin: 25px 0;">
    <h2 style="color: #ffd700; font-size: 22px; margin-top: 0;">🔮 Specialized Spiritual &amp; Psychic Reading Services in Brisbane</h2>
    
    <div style="margin-bottom: 20px;">
      <h3 style="color: #00ffcc; font-size: 18px; margin-bottom: 6px;">🃏 Tarot Readings Brisbane &amp; Clairvoyant Guidance</h3>
      <p style="color: #e0e0f0; line-height: 1.6; margin: 0;">
        Looking for accurate <strong>tarot readings in Brisbane</strong>? Charmaine uses sacred tarot cards and natural clairvoyant intuition to provide profound clarity into your love life, soulmate connections, finances, and career pathways. Every tarot reading connects directly with your spiritual guides to unveil answers to your most pressing life questions.
      </p>
    </div>

    <div style="margin-bottom: 20px;">
      <h3 style="color: #00ffcc; font-size: 18px; margin-bottom: 6px;">🕊️ Psychic Medium Readings Brisbane &amp; Spirit Communication</h3>
      <p style="color: #e0e0f0; line-height: 1.6; margin: 0;">
        As a trusted <strong>psychic medium in Brisbane</strong>, Charmaine delivers verifiable, heartfelt messages from passed loved ones and Guardian Angels on the other side. Whether you seek closure, spiritual reassurance, or guidance through grief, her medium readings bridge the physical and spiritual realms with empathy and truth.
      </p>
    </div>

    <div style="margin-bottom: 20px;">
      <h3 style="color: #00ffcc; font-size: 18px; margin-bottom: 6px;">📞 Phone Psychic Readings Australia Wide</h3>
      <p style="color: #e0e0f0; line-height: 1.6; margin: 0;">
        Connect with Charmaine from anywhere in the country. Our <strong>phone psychic readings across Australia</strong> offer the exact same accuracy and spiritual connection as an in-person consultation in Brisbane. Available for clients in Sydney, Melbourne, Gold Coast, Perth, Adelaide, and throughout Queensland.
      </p>
    </div>

    <div style="margin-bottom: 20px;">
      <h3 style="color: #00ffcc; font-size: 18px; margin-bottom: 6px;">🏰 House Clearings Brisbane &amp; Demon Protection</h3>
      <p style="color: #e0e0f0; line-height: 1.6; margin: 0;">
        Experiencing heavy spiritual disturbances, unexplained occurrences, or dark negative energy in your home? Charmaine specializes in professional <strong>house clearings in Brisbane</strong>, spirit release, and complete demonic protection. Cleanse your property, break curses, and restore peace and spiritual light to your sanctuary.
      </p>
    </div>

    <div>
      <h3 style="color: #00ffcc; font-size: 18px; margin-bottom: 6px;">🌿 Reiki Healing Brisbane &amp; Spiritual Energy Balancing</h3>
      <p style="color: #e0e0f0; line-height: 1.6; margin: 0;">
        Realign your spiritual chakras and release trapped emotional trauma with certified <strong>reiki healing in Brisbane</strong>. Charmaine combines divine energy channeling with spiritual healing to rejuvenate your aura, relieve physical stress, and revitalize your soul.
      </p>
    </div>
  </div>
'''

    # Place rich services directly after pensioner discount div if not already present
    if 'Specialized Spiritual &amp; Psychic Reading Services in Brisbane' not in content:
        pattern = r'(🌟 Pensioner &amp; Senior Discounts Available.*?</div\s*>)'
        if re.search(pattern, content, re.DOTALL):
            content = re.sub(pattern, r'\1' + rich_services_html, content, count=1, flags=re.DOTALL)
        else:
            print("Pensioner div not found, finding contain_right...")

    # 8. Add additional FAQ items if not present
    if 'Do you offer accurate Tarot Readings and Mediumship in Brisbane?' not in content:
        faq_addition = '''
    <div style="margin-bottom: 15px;">
      <h3 style="color: #fff; font-size: 16px; margin-bottom: 5px;">Do you offer accurate Tarot Readings and Mediumship in Brisbane?</h3>
      <p style="color: #ddd; margin: 0;">Yes, Charmaine provides professional in-person and phone tarot readings and mediumship readings across Brisbane to communicate with spirit guides, Guardian Angels, and passed loved ones.</p>
    </div>

    <div style="margin-bottom: 15px;">
      <h3 style="color: #fff; font-size: 16px; margin-bottom: 5px;">What is involved in a House Clearing or Demon Protection in Brisbane?</h3>
      <p style="color: #ddd; margin: 0;">Charmaine provides comprehensive spiritual house clearings across Brisbane properties to cleanse unwanted spirits, remove demonic oppression, and establish protective spiritual shields.</p>
    </div>
'''
        content = content.replace(
          '<div>\n      <h3 style="color: #fff; font-size: 16px; margin-bottom: 5px;">Which Brisbane suburbs are covered for readings?</h3>',
          faq_addition + '<div>\n      <h3 style="color: #fff; font-size: 16px; margin-bottom: 5px;">Which Brisbane suburbs are covered for readings?</h3>'
        )

    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Successfully upgraded SEO on {filename}")

if __name__ == "__main__":
    upgrade_index("index.html")
    upgrade_index("index.php")
