# Amazon Official Vector Logo (Clean Black Amazon Typography with Curved Orange Smile Arrow)
amazon_svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 70" width="120" height="70">
  <rect width="120" height="70" rx="12" fill="#ffffff"/>
  <!-- "amazon" Text -->
  <text x="60" y="38" font-family="'Plus Jakarta Sans', Arial, sans-serif" font-weight="900" font-size="20" fill="#111827" text-anchor="middle" letter-spacing="-0.5">amazon</text>
  <!-- Orange Smile Arrow -->
  <path d="M35 46 Q60 56 85 46" fill="none" stroke="#FF9900" stroke-width="3" stroke-linecap="round"/>
  <path d="M82 43 L88 47 L83 50 Z" fill="#FF9900"/>
</svg>"""

with open(r"D:\bharat-job\frontend\assets\logo-amazon.svg", "w", encoding="utf-8") as f:
    f.write(amazon_svg)

print("Saved logo-amazon.svg in frontend/assets/!")
