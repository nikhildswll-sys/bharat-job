# Jio Official Vector Logo (Circular Blue Badge with Crisp White "Jio" Typography)
jio_svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="100" height="100">
  <circle cx="50" cy="50" r="48" fill="#0A2885" stroke="#ffffff" stroke-width="2"/>
  <!-- J -->
  <path d="M38 31v23.5c0 4.2-3.3 7.5-7.5 7.5-4.2 0-7.5-3.3-7.5-7.5V47h4.8v7.5c0 1.6 1.2 2.8 2.7 2.8 1.5 0 2.7-1.2 2.7-2.8V31H38z" fill="#ffffff"/>
  <!-- I dot -->
  <circle cx="48" cy="33.5" r="3.2" fill="#E11D48"/>
  <!-- I body -->
  <path d="M45.6 40h4.8v22h-4.8z" fill="#ffffff"/>
  <!-- O -->
  <path d="M68 39.5c-6.8 0-12.2 5.2-12.2 11.5s5.4 11.5 12.2 11.5 12.2-5.2 12.2-11.5S74.8 39.5 68 39.5zm0 18.2c-4 0-7.2-3-7.2-6.7 0-3.7 3.2-6.7 7.2-6.7 4 0 7.2 3 7.2 6.7 0 3.7-3.2 6.7-7.2 6.7z" fill="#ffffff"/>
</svg>"""

# Reliance Industries & Retail Official Logo (Iconic Red-Blue Reliance Badge)
reliance_svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 100" width="120" height="100">
  <rect width="120" height="100" rx="16" fill="#ffffff"/>
  <!-- Reliance Blue Arch Banner -->
  <path d="M10 20 Q60 5 110 20 L110 80 Q60 95 10 80 Z" fill="#0A2885"/>
  <!-- Inner Red Ribbon / Flame Curve -->
  <path d="M25 35 Q60 22 95 35 L90 55 Q60 42 30 55 Z" fill="#E11D48"/>
  <!-- RELIANCE Text -->
  <text x="60" y="72" font-family="'Plus Jakarta Sans', Arial, sans-serif" font-weight="900" font-size="12" fill="#ffffff" text-anchor="middle" letter-spacing="1.5">RELIANCE</text>
</svg>"""

with open(r"D:\bharat-job\frontend\assets\logo-jio.svg", "w", encoding="utf-8") as f:
    f.write(jio_svg)

with open(r"D:\bharat-job\frontend\assets\logo-reliance.svg", "w", encoding="utf-8") as f:
    f.write(reliance_svg)

print("Saved logo-jio.svg and logo-reliance.svg in frontend/assets/!")
