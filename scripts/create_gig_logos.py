import os

assets_dir = r"D:\bharat-job\frontend\assets"
os.makedirs(assets_dir, exist_ok=True)

# 1. Zomato Official Vector Logo (Signature Red with Crisp White Typography)
zomato_svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 70" width="120" height="70">
  <rect width="120" height="70" rx="14" fill="#E23744"/>
  <text x="60" y="44" font-family="'Plus Jakarta Sans', Arial, Helvetica, sans-serif" font-weight="900" font-style="italic" font-size="22" fill="#FFFFFF" text-anchor="middle" letter-spacing="-0.5">zomato</text>
</svg>"""

# 2. Blinkit Official Vector Logo (Iconic Yellow with Green/Black Typography)
blinkit_svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 70" width="120" height="70">
  <rect width="120" height="70" rx="14" fill="#F8CB46"/>
  <text x="60" y="44" font-family="'Plus Jakarta Sans', Arial, Helvetica, sans-serif" font-weight="900" font-size="21" fill="#0C831F" text-anchor="middle" letter-spacing="-0.5">blink<tspan fill="#1C1C1C">it</tspan></text>
</svg>"""

# 3. Rapido Official Vector Logo (Iconic Yellow with Sharp Black Typography)
rapido_svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 70" width="120" height="70">
  <rect width="120" height="70" rx="14" fill="#FFDE00"/>
  <!-- Winged Bike Wheel Accent -->
  <circle cx="28" cy="35" r="9" fill="none" stroke="#222222" stroke-width="3"/>
  <circle cx="28" cy="35" r="3.5" fill="#222222"/>
  <path d="M22 28 L35 28" stroke="#222222" stroke-width="2.5" stroke-linecap="round"/>
  <text x="73" y="43" font-family="'Plus Jakarta Sans', Arial, Helvetica, sans-serif" font-weight="900" font-style="italic" font-size="20" fill="#222222" text-anchor="middle" letter-spacing="-0.3">rapido</text>
</svg>"""

# 4. Swiggy Official Vector Logo (Vibrant Orange with Iconic Location Pin S-cut)
swiggy_svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 70" width="120" height="70">
  <rect width="120" height="70" rx="14" fill="#FC8019"/>
  <!-- Swiggy Icon -->
  <g transform="translate(18, 16) scale(0.9)">
    <path d="M12 2 C6 2 2 6.5 2 12 C2 18 12 26 12 26 C12 26 22 18 22 12 C22 6.5 18 2 12 2 Z" fill="#FFFFFF"/>
    <path d="M12 7 C9.5 7 8 8.5 8 10 C8 12 11 12 12 13 C13.5 14 14 15 14 16.5 C14 18 12.5 19 10.5 19" fill="none" stroke="#FC8019" stroke-width="2.2" stroke-linecap="round"/>
  </g>
  <text x="74" y="44" font-family="'Plus Jakarta Sans', Arial, Helvetica, sans-serif" font-weight="900" font-size="20" fill="#FFFFFF" text-anchor="middle" letter-spacing="-0.4">SWIGGY</text>
</svg>"""

# 5. Swiggy Instamart Official Vector Logo (Deep Purple with Orange Accent)
instamart_svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 70" width="120" height="70">
  <rect width="120" height="70" rx="14" fill="#2B0E44"/>
  <text x="60" y="32" font-family="'Plus Jakarta Sans', Arial, Helvetica, sans-serif" font-weight="800" font-size="10" fill="#FC8019" text-anchor="middle" letter-spacing="1.5">SWIGGY</text>
  <text x="60" y="52" font-family="'Plus Jakarta Sans', Arial, Helvetica, sans-serif" font-weight="900" font-style="italic" font-size="18" fill="#FFFFFF" text-anchor="middle" letter-spacing="-0.3">instamart</text>
</svg>"""

logos = {
    "logo-zomato.svg": zomato_svg,
    "logo-blinkit.svg": blinkit_svg,
    "logo-rapido.svg": rapido_svg,
    "logo-swiggy.svg": swiggy_svg,
    "logo-instamart.svg": instamart_svg
}

for filename, content in logos.items():
    path = os.path.join(assets_dir, filename)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Created {filename} in {assets_dir}")
