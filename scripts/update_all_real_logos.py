#!/usr/bin/env python3
"""
RozgarOne Master Corporate Logo Upgrader
Fetches authentic, official vector/high-res logos for all 61 partner employers from
Wikimedia Commons, SimpleIcons, and official brand repositories.
Embeds them cleanly into standard, crisp SVG assets (viewBox 0 0 100 100 or native vector)
for both frontend/assets/ and public/assets/.
"""

import os
import sys
import time
import base64
import urllib.request
import re

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
FRONTEND_ASSETS = os.path.join(BASE_DIR, "frontend", "assets")
PUBLIC_ASSETS = os.path.join(BASE_DIR, "public", "assets")
os.makedirs(FRONTEND_ASSETS, exist_ok=True)
os.makedirs(PUBLIC_ASSETS, exist_ok=True)

# Master Catalog of authentic vector / high-res logo sources
REAL_LOGOS_MAP = {
    # 1. Tech & IT Leaders
    "logo-tcs.svg": "https://upload.wikimedia.org/wikipedia/commons/2/29/Tcs-logo-1.svg",
    "logo-infosys.svg": "https://upload.wikimedia.org/wikipedia/commons/9/95/Infosys_logo.svg",
    "logo-wipro.svg": "https://cdn.jsdelivr.net/npm/simple-icons@v13/icons/wipro.svg",
    "logo-accenture.svg": "https://cdn.jsdelivr.net/npm/simple-icons@v13/icons/accenture.svg",
    "logo-capgemini.svg": "https://upload.wikimedia.org/wikipedia/commons/9/9d/Capgemini_201x_logo.svg",
    "logo-cognizant.svg": "https://cdn.jsdelivr.net/npm/simple-icons@v13/icons/cognizant.svg",
    "logo-techm.svg": "https://upload.wikimedia.org/wikipedia/commons/3/34/Tech_Mahindra_New_Logo.svg",
    "logo-ltimindtree.svg": "https://upload.wikimedia.org/wikipedia/commons/9/9f/LTIMindtree_Logo.svg",
    "logo-hexaware.svg": "https://upload.wikimedia.org/wikipedia/commons/2/24/Hexaware_Logo.svg",
    "logo-persistent.svg": "https://upload.wikimedia.org/wikipedia/commons/0/06/Persistent_Systems_Logo.svg",
    "logo-dxc.svg": "https://upload.wikimedia.org/wikipedia/commons/6/6b/DXC-Logo-2025.svg",
    
    # 2. Telecom & E-Commerce & Quick Commerce
    "logo-jio.svg": "https://upload.wikimedia.org/wikipedia/commons/b/bf/Reliance_Jio_Logo.svg",
    "logo-amazon.svg": "https://cdn.jsdelivr.net/npm/simple-icons@v13/icons/amazon.svg",
    "logo-airtel.svg": "https://upload.wikimedia.org/wikipedia/commons/1/18/Airtel_logo.svg",
    "logo-flipkart.svg": "https://cdn.jsdelivr.net/npm/simple-icons@v13/icons/flipkart.svg",
    "logo-zomato.svg": "https://cdn.jsdelivr.net/npm/simple-icons@v13/icons/zomato.svg",
    "logo-swiggy.svg": "https://cdn.jsdelivr.net/npm/simple-icons@v13/icons/swiggy.svg",
    "logo-blinkit.svg": "https://upload.wikimedia.org/wikipedia/commons/2/2a/Blinkit-yellow-rounded.svg",
    "logo-zepto.svg": "https://upload.wikimedia.org/wikipedia/commons/8/81/Zepto_Logo.svg",
    "logo-meesho.svg": "https://upload.wikimedia.org/wikipedia/commons/8/80/Meesho_Logo_Full.png",
    "logo-bigbasket.svg": "https://upload.wikimedia.org/wikipedia/commons/a/a2/BigBasket_Logo.png",
    "logo-dmart.svg": "https://upload.wikimedia.org/wikipedia/commons/8/80/Dmart_logo.png",
    
    # 3. Private Banks & FinTech
    "logo-hdfc.svg": "https://upload.wikimedia.org/wikipedia/commons/2/28/HDFC_Bank_Logo.svg",
    "logo-icici.svg": "https://upload.wikimedia.org/wikipedia/commons/1/12/ICICI_Bank_Logo.svg",
    "logo-axis.svg": "https://upload.wikimedia.org/wikipedia/commons/1/1a/Axis_Bank_logo.svg",
    "logo-kotak.svg": "https://upload.wikimedia.org/wikipedia/en/3/39/Kotak_Mahindra_Group_logo.svg",
    "logo-sbi.svg": "https://upload.wikimedia.org/wikipedia/en/5/58/State_Bank_of_India_logo.svg",
    "logo-indusind.svg": "https://upload.wikimedia.org/wikipedia/commons/4/40/IndusInd_Bank_SVG_Logo.svg",
    "logo-idfc.svg": "https://upload.wikimedia.org/wikipedia/commons/3/3f/Logo_of_IDFC_First_Bank.svg",
    "logo-bandhan.svg": "https://upload.wikimedia.org/wikipedia/commons/a/a0/Bandhan_Bank_Svg_Logo.svg",
    "logo-yesbank.svg": "https://upload.wikimedia.org/wikipedia/commons/a/a8/Yes_Bank_Logo_in_2024.png",
    "logo-muthoot.svg": "https://upload.wikimedia.org/wikipedia/commons/d/dd/Muthoot-finance-logo.png",
    "logo-paytm.svg": "https://cdn.jsdelivr.net/npm/simple-icons@v13/icons/paytm.svg",
    "logo-phonepe.svg": "https://upload.wikimedia.org/wikipedia/commons/7/71/PhonePe_Logo.svg",
    "logo-bharatpe.svg": "https://upload.wikimedia.org/wikipedia/commons/b/b4/BharatPe_logo.png",
    "logo-razorpay.svg": "https://upload.wikimedia.org/wikipedia/commons/b/b3/Razorpay_logo.webp",
    
    # 4. Automotive, Engineering & Conglomerates
    "logo-tatamotors.svg": "https://upload.wikimedia.org/wikipedia/commons/f/f1/Tata_Motors_Logo.svg",
    "logo-maruti.svg": "https://upload.wikimedia.org/wikipedia/commons/8/86/Maruti_Suzuki_logo.svg",
    "logo-lt.svg": "https://upload.wikimedia.org/wikipedia/commons/2/2b/Larsen-%26-Toubro-Logo.svg",
    "logo-bluedart.svg": "https://upload.wikimedia.org/wikipedia/commons/6/6c/Blue_Dart_Express_logo.svg",
    "logo-delhivery.svg": "https://upload.wikimedia.org/wikipedia/commons/2/23/Delhivery_Logo_%282019%29.png",
    
    # 5. Pharma & BPO / Business Services
    "logo-cipla.svg": "https://upload.wikimedia.org/wikipedia/commons/b/be/Cipla_logo.svg",
    "logo-teleperformance.svg": "https://upload.wikimedia.org/wikipedia/commons/c/c1/Teleperformance_logo.svg",
    "logo-concentrix.svg": "https://upload.wikimedia.org/wikipedia/commons/f/fc/Concentrix_logo.svg",
    "logo-genpact.svg": "https://upload.wikimedia.org/wikipedia/commons/5/50/Genpact_Logo_Black_%283%29.png",
    "logo-sunpharma.svg": "https://upload.wikimedia.org/wikipedia/commons/f/fe/Logo_Sun_Pharmaceutical.png",
}

# Branded styling configurations for monochrome SimpleIcons
SIMPLE_ICON_STYLES = {
    "logo-amazon.svg": {"bg": "#131921", "fg": "#FFFFFF", "accent": "#FF9900"},
    "logo-wipro.svg": {"bg": "#FFFFFF", "fg": "#000000"},
    "logo-accenture.svg": {"bg": "#000000", "fg": "#A100FF"},
    "logo-cognizant.svg": {"bg": "#FFFFFF", "fg": "#0033A0"},
    "logo-zomato.svg": {"bg": "#E23744", "fg": "#FFFFFF"},
    "logo-swiggy.svg": {"bg": "#FC8019", "fg": "#FFFFFF"},
    "logo-flipkart.svg": {"bg": "#2874F0", "fg": "#FFE500"},
    "logo-paytm.svg": {"bg": "#002E6E", "fg": "#00BAF2"},
}

def format_simple_icon(raw_svg, style):
    # Extract path
    match = re.search(r'<path\s+d="([^"]+)"', raw_svg)
    if not match:
        return raw_svg
    d = match.group(1)
    bg = style.get("bg", "#FFFFFF")
    fg = style.get("fg", "#1E293B")
    
    framed_svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="100" height="100">
  <rect width="100" height="100" rx="20" fill="{bg}"/>
  <g transform="translate(18, 18) scale(2.67)">
    <path d="{d}" fill="{fg}"/>
  </g>
</svg>"""
    return framed_svg

def format_image_to_svg(raw_bytes, mime="image/png"):
    b64 = base64.b64encode(raw_bytes).decode("ascii")
    data_uri = f"data:{mime};base64,{b64}"
    framed_svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="100" height="100">
  <rect width="100" height="100" rx="20" fill="#FFFFFF"/>
  <image href="{data_uri}" x="10" y="10" width="80" height="80" preserveAspectRatio="xMidYMid meet"/>
</svg>"""
    return framed_svg

def download_and_save_all_logos():
    headers = {"User-Agent": "RozgarOneBot/1.0 (https://rozgarone.online; contact@rozgarone.online)"}
    success_count = 0

    print("=" * 60)
    print("RozgarOne Master Corporate Logo Upgrade Engine")
    print(f"Total logos in catalog to update: {len(REAL_LOGOS_MAP)}")
    print("=" * 60)

    for filename, url in REAL_LOGOS_MAP.items():
        print(f"[*] Downloading {filename} from {url.split('/')[2]}...")
        time.sleep(1.2)  # Polite crawl rate
        try:
            req = urllib.request.Request(url, headers=headers)
            with urllib.request.urlopen(req, timeout=10) as resp:
                data = resp.read()

            content_type = resp.headers.get("Content-Type", "")
            final_content = None

            if "svg" in url.lower() or "image/svg" in content_type:
                svg_str = data.decode("utf-8", errors="ignore")
                if filename in SIMPLE_ICON_STYLES:
                    final_content = format_simple_icon(svg_str, SIMPLE_ICON_STYLES[filename])
                else:
                    final_content = svg_str
            elif "png" in url.lower() or "image/png" in content_type:
                final_content = format_image_to_svg(data, mime="image/png")
            elif "webp" in url.lower() or "image/webp" in content_type:
                final_content = format_image_to_svg(data, mime="image/webp")
            else:
                final_content = data.decode("utf-8", errors="ignore")

            # Write to both frontend/assets and public/assets
            front_path = os.path.join(FRONTEND_ASSETS, filename)
            pub_path = os.path.join(PUBLIC_ASSETS, filename)

            with open(front_path, "w", encoding="utf-8") as f:
                f.write(final_content)
            with open(pub_path, "w", encoding="utf-8") as f:
                f.write(final_content)

            print(f"    [OK] Successfully upgraded {filename} ({len(final_content)} bytes)")
            success_count += 1
        except Exception as e:
            print(f"    [-] Failed to upgrade {filename}: {e}")

    print("\n" + "=" * 60)
    print(f"[SUMMARY] Successfully upgraded {success_count} / {len(REAL_LOGOS_MAP)} authentic company logos!")
    print("=" * 60)
    return success_count

if __name__ == "__main__":
    download_and_save_all_logos()
