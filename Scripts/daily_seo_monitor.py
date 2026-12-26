#!/usr/bin/env python3
"""
SusanCarrier.com - Automated Daily SEO & Keyword Monitor
Audits all core landing pages for meta tags, Schema markup, Canonical links,
GA4 integration, Core Web Vitals tracker, heading hierarchy, image alts,
and high-converting Australian psychic search keywords.
"""

import os
import sys
import re
import json
import urllib.request
import urllib.error
import time
from datetime import datetime

# Configure UTF-8 encoding for Windows console
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

WORKSPACE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIVE_DOMAIN = "https://www.susancarrier.com"

TARGET_KEYWORD_MATRIX = [
    "psychic brisbane",
    "clairvoyant brisbane",
    "psychic carina",
    "tarot readings brisbane",
    "medium readings brisbane",
    "house clearings brisbane",
    "demon protection",
    "phone psychic readings australia",
    "angel readings brisbane",
    "psychic chermside",
    "psychic south bank",
    "psychic new farm",
    "psychic paddington",
    "psychic gold coast",
    "reiki brisbane"
]

CORE_PAGES = [
    "index.html",
    "index.php",
    "carina.html",
    "chermside.html",
    "south-bank.html",
    "wynnum.html",
    "mt-gravatt.html",
    "new-farm.html",
    "paddington.html",
    "gold-coast.html",
    "canberra.html",
    "about_us.html",
    "book.html",
    "reiki.html",
    "spells.html",
    "haunted_house.html",
    "happy_home.html",
    "tarot-readings-brisbane.html",
    "phone-psychic-readings-australia.html"
]

def extract_meta(html_content, name_or_prop):
    match = re.search(
        rf'<meta\s+[^>]*(?:name|property)=["\']{re.escape(name_or_prop)}["\'][^>]*content=["\']([^"\']*)["\']',
        html_content,
        re.IGNORECASE
    )
    if not match:
        match = re.search(
            rf'<meta\s+[^>]*content=["\']([^"\']*)["\'][^>]*(?:name|property)=["\']{re.escape(name_or_prop)}["\']',
            html_content,
            re.IGNORECASE
        )
    return match.group(1) if match else None

def extract_title(html_content):
    match = re.search(r'<title>([^<]*)</title>', html_content, re.IGNORECASE)
    return match.group(1).strip() if match else None

def extract_canonical(html_content):
    match = re.search(r'<link\s+[^>]*rel=["\']canonical["\'][^>]*href=["\']([^"\']*)["\']', html_content, re.IGNORECASE)
    return match.group(1).strip() if match else None

def extract_h1_tags(html_content):
    # Remove HTML comments first to prevent matching commented-out elements
    no_comments = re.sub(r'<!--.*?-->', '', html_content, flags=re.DOTALL)
    matches = re.findall(r'<h1[^>]*>(.*?)</h1>', no_comments, re.IGNORECASE | re.DOTALL)
    cleaned = []
    for m in matches:
        text = re.sub(r'<[^>]+>', '', m).strip()
        if text:
            cleaned.append(text)
    return cleaned

def audit_file(filepath, filename):
    with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()

    title = extract_title(content)
    desc = extract_meta(content, 'description')
    canon = extract_canonical(content)
    has_ga4 = 'G-8D5H1SD9EM' in content
    has_perf_tracker = 'seo-tracker.js' in content
    has_schema = bool(re.search(r'<script[^>]+application/ld\+json', content, re.IGNORECASE))
    has_og = bool(extract_meta(content, 'og:title')) and bool(extract_meta(content, 'og:description'))
    h1s = extract_h1_tags(content)

    # Check images alt compliance
    imgs = re.findall(r'<img\s+[^>]*>', content, re.IGNORECASE)
    missing_alts = [img for img in imgs if 'alt=' not in img.lower() or re.search(r'alt=["\']\s*["\']', img, re.I)]

    # Clean body text for keyword matching
    body = re.sub(r'<script.*?</script>', ' ', content, flags=re.DOTALL)
    body = re.sub(r'<style.*?</style>', ' ', body, flags=re.DOTALL)
    body = re.sub(r'<meta.*?>', ' ', body, flags=re.DOTALL)
    body = re.sub(r'<title.*?</title>', ' ', body, flags=re.DOTALL)
    body_text = re.sub(r'<[^>]+>', ' ', body).lower()
    matched_keywords = [kw for kw in TARGET_KEYWORD_MATRIX if kw in body_text]

    issues = []
    if not title:
        issues.append("Missing <title> tag")
    elif len(title) < 30 or len(title) > 70:
        issues.append(f"Title length ({len(title)} chars) outside optimal 30-70 range")

    if not desc:
        issues.append("Missing meta description")
    elif len(desc) < 70 or len(desc) > 170:
        issues.append(f"Meta description length ({len(desc)} chars) outside optimal 70-170 range")

    if not canon:
        issues.append("Missing <link rel='canonical'> tag")

    if not has_ga4:
        issues.append("Missing GA4 tag G-8D5H1SD9EM")

    if not has_perf_tracker:
        issues.append("Missing seo-tracker.js")

    if not has_schema:
        issues.append("Missing Schema.org JSON-LD")

    if len(h1s) != 1:
        issues.append(f"H1 count is {len(h1s)} (expected 1 primary H1)")

    page_score = 100 - (len(issues) * 10)
    page_score = max(page_score, 40)

    return {
        "file": filename,
        "score": page_score,
        "title": title,
        "description": desc,
        "canonical": canon,
        "h1_count": len(h1s),
        "h1_samples": h1s[:2],
        "has_ga4": has_ga4,
        "has_perf_tracker": has_perf_tracker,
        "has_schema": has_schema,
        "has_og": has_og,
        "total_images": len(imgs),
        "missing_alts": len(missing_alts),
        "matched_keywords_count": len(matched_keywords),
        "matched_keywords": matched_keywords,
        "issues": issues
    }

def check_live_domain():
    start = time.time()
    try:
        req = urllib.request.Request(
            LIVE_DOMAIN,
            headers={'User-Agent': 'SusanCarrier-SEOMonitor/2.0'}
        )
        with urllib.request.urlopen(req, timeout=10) as response:
            latency = round((time.time() - start) * 1000, 2)
            return {
                "online": True,
                "status_code": response.status,
                "domain": LIVE_DOMAIN,
                "latency_ms": latency
            }
    except Exception as e:
        return {
            "online": False,
            "error": str(e),
            "domain": LIVE_DOMAIN,
            "latency_ms": 0
        }

def run_daily_seo_audit():
    now_str = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    print("=" * 80)
    print(f"[*] SusanCarrier.com Daily SEO & Keyword Audit - {now_str}")
    print("=" * 80)

    live_status = check_live_domain()
    status_str = f"ONLINE (Status {live_status.get('status_code')} | {live_status.get('latency_ms')} ms)" if live_status["online"] else f"OFFLINE ({live_status.get('error')})"
    print(f"Server Status: {status_str} | URL: {LIVE_DOMAIN}")

    results = []
    total_score = 0

    for page in CORE_PAGES:
        filepath = os.path.join(WORKSPACE_DIR, page)
        if os.path.exists(filepath):
            audit = audit_file(filepath, page)
            results.append(audit)
            total_score += audit["score"]

    avg_score = round(total_score / len(results)) if results else 0
    print(f"\nOverall Technical SEO Score: {avg_score} / 100\n")

    print(f"{'Page':<20} | {'Score':<6} | {'H1':<4} | {'Canon':<6} | {'GA4':<5} | {'Schema':<6} | {'Keywords':<8}")
    print("-" * 80)
    for r in results:
        ga_flag = "[OK]" if r["has_ga4"] else "[--]"
        sc_flag = "[OK]" if r["has_schema"] else "[--]"
        cn_flag = "[OK]" if r["canonical"] else "[--]"
        h1_str = str(r["h1_count"])
        print(f"{r['file']:<20} | {r['score']:<6} | {h1_str:<4} | {cn_flag:<6} | {ga_flag:<5} | {sc_flag:<6} | {r['matched_keywords_count']:<8}")

    logs_dir = os.path.join(WORKSPACE_DIR, "logs")
    os.makedirs(logs_dir, exist_ok=True)
    report_file = os.path.join(logs_dir, "seo_daily_report.json")
    md_report_file = os.path.join(logs_dir, "SEO_DAILY_REPORT.md")

    report_payload = {
        "timestamp": datetime.now().isoformat(),
        "live_status": live_status,
        "overall_seo_score": avg_score,
        "target_keywords": TARGET_KEYWORD_MATRIX,
        "pages_audited": len(results),
        "results": results
    }

    with open(report_file, "w", encoding="utf-8") as f:
        json.dump(report_payload, f, indent=2)

    # Generate Markdown Daily Report
    with open(md_report_file, "w", encoding="utf-8") as f:
        f.write(f"# 📊 SusanCarrier.com Daily SEO Report\n\n")
        f.write(f"**Generated:** {now_str}  \n")
        f.write(f"**Server Status:** {'🟢 ONLINE (HTTP 200)' if live_status['online'] else '🔴 OFFLINE'} (Latency: {live_status.get('latency_ms', 0)}ms)  \n")
        f.write(f"**Overall Technical SEO Score:** **{avg_score} / 100**  \n\n")
        f.write(f"## 📋 Page-by-Page Audit Breakdown\n\n")
        f.write(f"| Page | SEO Score | H1 Count | Canonical | GA4 | Schema | Target Keywords Matched |\n")
        f.write(f"| :--- | :---: | :---: | :---: | :---: | :---: | :---: |\n")
        for r in results:
            f.write(f"| `{r['file']}` | **{r['score']}%** | {r['h1_count']} | {'✅' if r['canonical'] else '❌'} | {'✅' if r['has_ga4'] else '❌'} | {'✅' if r['has_schema'] else '❌'} | **{r['matched_keywords_count']}** |\n")
        f.write(f"\n---\n*Report automatically generated by SusanCarrier SEO Monitor.*\n")

    print(f"\n[+] Daily audit JSON logged to: {report_file}")
    print(f"[+] Daily audit Markdown logged to: {md_report_file}")
    print("=" * 80)
    return report_payload

if __name__ == "__main__":
    run_daily_seo_audit()
