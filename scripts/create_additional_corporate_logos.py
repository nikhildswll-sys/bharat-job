import os

assets_dir = r"D:\bharat-job\frontend\assets"
os.makedirs(assets_dir, exist_ok=True)

logos = {
    # TCS: Deep Tata blue with white bold TCS typography
    "logo-tcs.svg": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="100" height="100">
  <rect width="100" height="100" rx="20" fill="#0F172A"/>
  <rect x="8" y="8" width="84" height="84" rx="16" fill="#003366"/>
  <text x="50" y="58" font-family="'Plus Jakarta Sans', Arial, Helvetica, sans-serif" font-weight="900" font-size="28" fill="#FFFFFF" text-anchor="middle" letter-spacing="1">TCS</text>
  <text x="50" y="74" font-family="'Plus Jakarta Sans', Arial, Helvetica, sans-serif" font-weight="700" font-size="9" fill="#38BDF8" text-anchor="middle" letter-spacing="1.5">TATA</text>
</svg>""",

    # Infosys: Signature Infosys blue with bold typography
    "logo-infosys.svg": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="100" height="100">
  <rect width="100" height="100" rx="20" fill="#007CC3"/>
  <text x="50" y="58" font-family="'Plus Jakarta Sans', Arial, Helvetica, sans-serif" font-weight="900" font-size="22" fill="#FFFFFF" text-anchor="middle" letter-spacing="-0.5">Infosys</text>
  <rect x="25" y="68" width="50" height="3" rx="1.5" fill="#FFFFFF"/>
</svg>""",

    # Wipro: Clean white background with multi-color dots ring and wipro typography
    "logo-wipro.svg": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="100" height="100">
  <rect width="100" height="100" rx="20" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="2"/>
  <circle cx="50" cy="35" r="5" fill="#E11925"/>
  <circle cx="65" cy="42" r="4.5" fill="#F59E0B"/>
  <circle cx="62" cy="58" r="4.5" fill="#10B981"/>
  <circle cx="38" cy="58" r="4.5" fill="#3B82F6"/>
  <circle cx="35" cy="42" r="4.5" fill="#8B5CF6"/>
  <text x="50" y="78" font-family="'Plus Jakarta Sans', Arial, Helvetica, sans-serif" font-weight="900" font-size="18" fill="#1E293B" text-anchor="middle" letter-spacing="0.5">wipro</text>
</svg>""",

    # HCLTech: Vibrant modern blue with HCLTech text
    "logo-hcl.svg": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="100" height="100">
  <rect width="100" height="100" rx="20" fill="#0052CC"/>
  <text x="50" y="52" font-family="'Plus Jakarta Sans', Arial, Helvetica, sans-serif" font-weight="900" font-size="24" fill="#FFFFFF" text-anchor="middle" letter-spacing="1">HCL</text>
  <text x="50" y="72" font-family="'Plus Jakarta Sans', Arial, Helvetica, sans-serif" font-weight="700" font-size="13" fill="#60A5FA" text-anchor="middle" letter-spacing="1">Tech</text>
</svg>""",

    # Cognizant: Signature navy blue with bold white Cognizant
    "logo-cognizant.svg": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="100" height="100">
  <rect width="100" height="100" rx="20" fill="#000048"/>
  <path d="M28 32 C38 22 62 22 72 32 C78 38 78 48 72 54 L50 76 L28 54 C22 48 22 38 28 32 Z" fill="none" stroke="#0066FF" stroke-width="4.5"/>
  <text x="50" y="55" font-family="'Plus Jakarta Sans', Arial, Helvetica, sans-serif" font-weight="900" font-size="15" fill="#FFFFFF" text-anchor="middle">cognizant</text>
</svg>""",

    # Tech Mahindra: Dark slate with signature red triangle accents
    "logo-techm.svg": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="100" height="100">
  <rect width="100" height="100" rx="20" fill="#1E293B"/>
  <rect x="22" y="24" width="24" height="24" rx="4" fill="#E11925"/>
  <rect x="54" y="24" width="24" height="24" rx="4" fill="#E11925"/>
  <rect x="38" y="44" width="24" height="24" rx="4" fill="#E11925"/>
  <text x="50" y="82" font-family="'Plus Jakarta Sans', Arial, Helvetica, sans-serif" font-weight="900" font-size="13" fill="#FFFFFF" text-anchor="middle" letter-spacing="0.5">TechM</text>
</svg>""",

    # Flipkart: Iconic bright blue with signature yellow shopping bag 'f'
    "logo-flipkart.svg": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="100" height="100">
  <rect width="100" height="100" rx="20" fill="#2874F0"/>
  <path d="M35 34 L65 34 L62 72 L38 72 Z" fill="#FFE500"/>
  <path d="M44 34 C44 26 56 26 56 34" fill="none" stroke="#2874F0" stroke-width="3.5"/>
  <text x="50" y="60" font-family="'Plus Jakarta Sans', Arial, Helvetica, sans-serif" font-weight="900" font-style="italic" font-size="20" fill="#2874F0" text-anchor="middle">f</text>
  <text x="50" y="86" font-family="'Plus Jakarta Sans', Arial, Helvetica, sans-serif" font-weight="900" font-style="italic" font-size="12" fill="#FFFFFF" text-anchor="middle">Flipkart</text>
</svg>""",

    # HDFC Bank: Classic corporate navy & red block
    "logo-hdfc.svg": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="100" height="100">
  <rect width="100" height="100" rx="20" fill="#004C8F"/>
  <rect x="22" y="22" width="56" height="56" rx="8" fill="#ED232A"/>
  <rect x="34" y="34" width="32" height="32" fill="#004C8F"/>
  <rect x="42" y="42" width="16" height="16" fill="#ED232A"/>
  <text x="50" y="90" font-family="'Plus Jakarta Sans', Arial, Helvetica, sans-serif" font-weight="900" font-size="10" fill="#FFFFFF" text-anchor="middle" letter-spacing="1">HDFC BANK</text>
</svg>""",

    # ICICI Bank: Signature maroon & orange
    "logo-icici.svg": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="100" height="100">
  <rect width="100" height="100" rx="20" fill="#B02A30"/>
  <circle cx="50" cy="44" r="22" fill="#F58220"/>
  <circle cx="50" cy="44" r="14" fill="#B02A30"/>
  <text x="50" y="82" font-family="'Plus Jakarta Sans', Arial, Helvetica, sans-serif" font-weight="900" font-size="13" fill="#FFFFFF" text-anchor="middle" letter-spacing="1">ICICI Bank</text>
</svg>""",

    # Axis Bank: Signature burgundy maroon with white geometric 'A'
    "logo-axis.svg": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="100" height="100">
  <rect width="100" height="100" rx="20" fill="#97144D"/>
  <path d="M50 20 L28 62 L44 62 L50 48 L56 62 L72 62 Z" fill="#FFFFFF"/>
  <text x="50" y="82" font-family="'Plus Jakarta Sans', Arial, Helvetica, sans-serif" font-weight="900" font-size="12" fill="#FFFFFF" text-anchor="middle" letter-spacing="1">AXIS BANK</text>
</svg>""",

    # Kotak Mahindra Bank: Signature red with white infinity loop
    "logo-kotak.svg": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="100" height="100">
  <rect width="100" height="100" rx="20" fill="#ED1C24"/>
  <path d="M36 46 C30 46 25 50 25 56 C25 62 30 66 36 66 C44 66 50 56 50 56 C50 56 56 66 64 66 C70 66 75 62 75 56 C75 50 70 46 64 46 C56 46 50 56 50 56 C50 56 44 46 36 46 Z" fill="none" stroke="#FFFFFF" stroke-width="4.5"/>
  <text x="50" y="82" font-family="'Plus Jakarta Sans', Arial, Helvetica, sans-serif" font-weight="900" font-size="14" fill="#FFFFFF" text-anchor="middle" letter-spacing="0.5">kotak</text>
</svg>""",

    # Delhivery: Dark charcoal with red speed box
    "logo-delhivery.svg": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="100" height="100">
  <rect width="100" height="100" rx="20" fill="#1C1C1C"/>
  <rect x="25" y="24" width="22" height="22" rx="4" fill="#E21B22"/>
  <text x="50" y="68" font-family="'Plus Jakarta Sans', Arial, Helvetica, sans-serif" font-weight="900" font-size="15" fill="#FFFFFF" text-anchor="middle" letter-spacing="-0.5">DELHIVERY</text>
</svg>""",

    # Airtel: Iconic vibrant red with white stream
    "logo-airtel.svg": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="100" height="100">
  <rect width="100" height="100" rx="20" fill="#EE0000"/>
  <path d="M32 64 C32 40 46 30 60 30 C70 30 74 38 72 46 C70 54 62 58 52 58 C42 58 36 52 36 44" fill="none" stroke="#FFFFFF" stroke-width="5.5" stroke-linecap="round"/>
  <text x="50" y="84" font-family="'Plus Jakarta Sans', Arial, Helvetica, sans-serif" font-weight="900" font-size="15" fill="#FFFFFF" text-anchor="middle">airtel</text>
</svg>""",

    # Paytm: Deep navy blue with iconic cyan & white typography
    "logo-paytm.svg": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="100" height="100">
  <rect width="100" height="100" rx="20" fill="#002E6E"/>
  <text x="50" y="58" font-family="'Plus Jakarta Sans', Arial, Helvetica, sans-serif" font-weight="900" font-size="24" fill="#FFFFFF" text-anchor="middle">Pay<tspan fill="#00BAF2">tm</tspan></text>
</svg>""",

    # PhonePe: Rich signature violet purple with white Devanagari/Latin 'Pe'
    "logo-phonepe.svg": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="100" height="100">
  <rect width="100" height="100" rx="20" fill="#5F259F"/>
  <circle cx="50" cy="46" r="24" fill="#6739B7"/>
  <text x="50" y="54" font-family="'Plus Jakarta Sans', Arial, Helvetica, sans-serif" font-weight="900" font-size="24" fill="#FFFFFF" text-anchor="middle">पे</text>
  <text x="50" y="82" font-family="'Plus Jakarta Sans', Arial, Helvetica, sans-serif" font-weight="800" font-size="11" fill="#FFFFFF" text-anchor="middle" letter-spacing="0.5">PhonePe</text>
</svg>"""
}

for name, svg_code in logos.items():
    p = os.path.join(assets_dir, name)
    with open(p, "w", encoding="utf-8") as f:
        f.write(svg_code)

print(f"Successfully generated {len(logos)} official corporate SVG logos!")
