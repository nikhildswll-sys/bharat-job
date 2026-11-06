import os

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
assets_dir = os.path.join(BASE_DIR, "frontend", "assets")
os.makedirs(assets_dir, exist_ok=True)

new_logos = {
    "logo-accenture.svg": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">
  <rect width="100" height="100" rx="20" fill="#000000"/>
  <path d="M42 28 L58 48 L42 68" stroke="#a100ff" stroke-width="9" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
  <text x="50" y="86" fill="#ffffff" font-size="11" font-weight="900" font-family="Arial, sans-serif" text-anchor="middle">accenture</text>
</svg>""",

    "logo-capgemini.svg": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">
  <rect width="100" height="100" rx="20" fill="#0070ad"/>
  <path d="M30 52 C30 35 45 32 58 40 C52 42 46 48 48 55 C50 62 60 62 65 58 C68 68 55 75 42 70 C34 66 30 59 30 52 Z" fill="#ffffff"/>
  <text x="50" y="86" fill="#ffffff" font-size="10" font-weight="900" font-family="Arial, sans-serif" text-anchor="middle">Capgemini</text>
</svg>""",

    "logo-ltimindtree.svg": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">
  <rect width="100" height="100" rx="20" fill="#1e293b"/>
  <text x="50" y="48" fill="#38bdf8" font-size="18" font-weight="900" font-family="Arial, sans-serif" text-anchor="middle">LTI</text>
  <text x="50" y="70" fill="#f59e0b" font-size="12" font-weight="800" font-family="Arial, sans-serif" text-anchor="middle">Mindtree</text>
</svg>""",

    "logo-zepto.svg": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">
  <rect width="100" height="100" rx="20" fill="#ff385c"/>
  <text x="50" y="62" fill="#ffffff" font-size="26" font-weight="900" font-family="Arial, sans-serif" text-anchor="middle">zepto</text>
</svg>""",

    "logo-bigbasket.svg": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">
  <rect width="100" height="100" rx="20" fill="#84c225"/>
  <text x="40" y="62" fill="#ba181b" font-size="34" font-weight="900" font-family="Arial, sans-serif" text-anchor="middle">b</text>
  <text x="64" y="62" fill="#ffffff" font-size="34" font-weight="900" font-family="Arial, sans-serif" text-anchor="middle">b</text>
  <text x="50" y="82" fill="#ffffff" font-size="9" font-weight="bold" font-family="Arial, sans-serif" text-anchor="middle">bigbasket</text>
</svg>""",

    "logo-dmart.svg": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">
  <rect width="100" height="100" rx="20" fill="#008000"/>
  <text x="50" y="62" fill="#ffffff" font-size="22" font-weight="900" font-family="Arial, sans-serif" text-anchor="middle">D&#9733;Mart</text>
</svg>""",

    "logo-zudio.svg": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">
  <rect width="100" height="100" rx="20" fill="#000000"/>
  <text x="50" y="60" fill="#ffffff" font-size="22" font-weight="900" font-family="Arial, sans-serif" text-anchor="middle">ZUDIO</text>
  <text x="50" y="78" fill="#e2e8f0" font-size="8" font-weight="bold" font-family="Arial, sans-serif" text-anchor="middle">TATA ENTERPRISE</text>
</svg>""",

    "logo-bajaj.svg": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">
  <rect width="100" height="100" rx="20" fill="#00529b"/>
  <text x="50" y="52" fill="#ffffff" font-size="20" font-weight="900" font-family="Arial, sans-serif" text-anchor="middle">BAJAJ</text>
  <text x="50" y="72" fill="#60a5fa" font-size="11" font-weight="800" font-family="Arial, sans-serif" text-anchor="middle">FINSERV</text>
</svg>""",

    "logo-indusind.svg": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">
  <rect width="100" height="100" rx="20" fill="#800000"/>
  <text x="50" y="52" fill="#ffffff" font-size="14" font-weight="900" font-family="Arial, sans-serif" text-anchor="middle">IndusInd</text>
  <text x="50" y="72" fill="#fcd34d" font-size="12" font-weight="800" font-family="Arial, sans-serif" text-anchor="middle">Bank</text>
</svg>""",

    "logo-idfc.svg": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">
  <rect width="100" height="100" rx="20" fill="#990000"/>
  <text x="50" y="52" fill="#ffffff" font-size="18" font-weight="900" font-family="Arial, sans-serif" text-anchor="middle">IDFC</text>
  <text x="50" y="72" fill="#fef08a" font-size="11" font-weight="bold" font-family="Arial, sans-serif" text-anchor="middle">FIRST Bank</text>
</svg>""",

    "logo-bandhan.svg": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">
  <rect width="100" height="100" rx="20" fill="#e05206"/>
  <text x="50" y="52" fill="#ffffff" font-size="15" font-weight="900" font-family="Arial, sans-serif" text-anchor="middle">Bandhan</text>
  <text x="50" y="72" fill="#ffffff" font-size="12" font-weight="800" font-family="Arial, sans-serif" text-anchor="middle">Bank</text>
</svg>""",

    "logo-tatamotors.svg": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">
  <rect width="100" height="100" rx="20" fill="#003366"/>
  <text x="50" y="48" fill="#ffffff" font-size="18" font-weight="900" font-family="Arial, sans-serif" text-anchor="middle">TATA</text>
  <text x="50" y="70" fill="#93c5fd" font-size="11" font-weight="bold" font-family="Arial, sans-serif" text-anchor="middle">MOTORS</text>
</svg>""",

    "logo-mahindra.svg": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">
  <rect width="100" height="100" rx="20" fill="#e31837"/>
  <text x="50" y="60" fill="#ffffff" font-size="14" font-weight="900" font-family="Arial, sans-serif" text-anchor="middle">Mahindra</text>
</svg>""",

    "logo-bluedart.svg": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">
  <rect width="100" height="100" rx="20" fill="#003399"/>
  <text x="50" y="48" fill="#ffcc00" font-size="14" font-weight="900" font-family="Arial, sans-serif" text-anchor="middle">BLUE</text>
  <text x="50" y="72" fill="#ffffff" font-size="14" font-weight="900" font-family="Arial, sans-serif" text-anchor="middle">DART</text>
</svg>""",

    "logo-genpact.svg": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">
  <rect width="100" height="100" rx="20" fill="#ff5300"/>
  <text x="50" y="60" fill="#ffffff" font-size="16" font-weight="900" font-family="Arial, sans-serif" text-anchor="middle">genpact</text>
</svg>""",

    "logo-concentrix.svg": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">
  <rect width="100" height="100" rx="20" fill="#003f6b"/>
  <text x="50" y="58" fill="#ffffff" font-size="11" font-weight="900" font-family="Arial, sans-serif" text-anchor="middle">CONCENTRIX</text>
</svg>""",

    "logo-teleperformance.svg": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">
  <rect width="100" height="100" rx="20" fill="#782386"/>
  <text x="50" y="48" fill="#ffffff" font-size="28" font-weight="900" font-family="Arial, sans-serif" text-anchor="middle">TP</text>
  <text x="50" y="74" fill="#f5d0fe" font-size="8" font-weight="bold" font-family="Arial, sans-serif" text-anchor="middle">Teleperformance</text>
</svg>""",

    "logo-meesho.svg": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">
  <rect width="100" height="100" rx="20" fill="#570034"/>
  <text x="50" y="62" fill="#f43f5e" font-size="18" font-weight="900" font-family="Arial, sans-serif" text-anchor="middle">meesho</text>
</svg>""",

    "logo-act.svg": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">
  <rect width="100" height="100" rx="20" fill="#00a859"/>
  <text x="50" y="55" fill="#ffffff" font-size="22" font-weight="900" font-family="Arial, sans-serif" text-anchor="middle">ACT</text>
  <text x="50" y="75" fill="#ffffff" font-size="10" font-weight="bold" font-family="Arial, sans-serif" text-anchor="middle">Fibernet</text>
</svg>""",

    "logo-apollo.svg": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">
  <rect width="100" height="100" rx="20" fill="#024d38"/>
  <text x="50" y="52" fill="#f59e0b" font-size="16" font-weight="900" font-family="Arial, sans-serif" text-anchor="middle">Apollo</text>
  <text x="50" y="72" fill="#ffffff" font-size="10" font-weight="bold" font-family="Arial, sans-serif" text-anchor="middle">Pharmacy</text>
</svg>""",

    "logo-shadowfax.svg": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">
  <rect width="100" height="100" rx="20" fill="#0c1a30"/>
  <text x="50" y="58" fill="#00ffcc" font-size="13" font-weight="900" font-family="Arial, sans-serif" text-anchor="middle">SHADOWFAX</text>
</svg>""",

    "logo-porter.svg": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">
  <rect width="100" height="100" rx="20" fill="#1d4ed8"/>
  <text x="50" y="62" fill="#ffffff" font-size="22" font-weight="900" font-family="Arial, sans-serif" text-anchor="middle">PORTER</text>
</svg>""",

    "logo-xpressbees.svg": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">
  <rect width="100" height="100" rx="20" fill="#111827"/>
  <text x="50" y="58" fill="#f59e0b" font-size="12" font-weight="900" font-family="Arial, sans-serif" text-anchor="middle">XPRESSBEES</text>
</svg>""",

    "logo-yesbank.svg": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">
  <rect width="100" height="100" rx="20" fill="#005696"/>
  <text x="50" y="50" fill="#ffffff" font-size="22" font-weight="900" font-family="Arial, sans-serif" text-anchor="middle">YES</text>
  <text x="50" y="72" fill="#ef4444" font-size="12" font-weight="900" font-family="Arial, sans-serif" text-anchor="middle">BANK</text>
</svg>""",

    "logo-muthoot.svg": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">
  <rect width="100" height="100" rx="20" fill="#b91c1c"/>
  <text x="50" y="52" fill="#ffffff" font-size="14" font-weight="900" font-family="Arial, sans-serif" text-anchor="middle">Muthoot</text>
  <text x="50" y="72" fill="#fef08a" font-size="10" font-weight="bold" font-family="Arial, sans-serif" text-anchor="middle">Finance</text>
</svg>""",

    "logo-tatacapital.svg": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">
  <rect width="100" height="100" rx="20" fill="#0284c7"/>
  <text x="50" y="50" fill="#ffffff" font-size="16" font-weight="900" font-family="Arial, sans-serif" text-anchor="middle">TATA</text>
  <text x="50" y="72" fill="#f0f9ff" font-size="11" font-weight="bold" font-family="Arial, sans-serif" text-anchor="middle">CAPITAL</text>
</svg>""",

    "logo-lt.svg": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">
  <rect width="100" height="100" rx="20" fill="#003865"/>
  <text x="50" y="62" fill="#ffffff" font-size="28" font-weight="900" font-family="Arial, sans-serif" text-anchor="middle">L&amp;T</text>
</svg>""",

    "logo-maruti.svg": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">
  <rect width="100" height="100" rx="20" fill="#1e3a8a"/>
  <text x="50" y="50" fill="#ffffff" font-size="16" font-weight="900" font-family="Arial, sans-serif" text-anchor="middle">MARUTI</text>
  <text x="50" y="72" fill="#f87171" font-size="12" font-weight="bold" font-family="Arial, sans-serif" text-anchor="middle">SUZUKI</text>
</svg>""",

    "logo-sunpharma.svg": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">
  <rect width="100" height="100" rx="20" fill="#ea580c"/>
  <text x="50" y="50" fill="#ffffff" font-size="18" font-weight="900" font-family="Arial, sans-serif" text-anchor="middle">SUN</text>
  <text x="50" y="70" fill="#fff7ed" font-size="11" font-weight="bold" font-family="Arial, sans-serif" text-anchor="middle">PHARMA</text>
</svg>""",

    "logo-cipla.svg": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">
  <rect width="100" height="100" rx="20" fill="#0f766e"/>
  <text x="50" y="60" fill="#ffffff" font-size="22" font-weight="900" font-family="Arial, sans-serif" text-anchor="middle">Cipla</text>
</svg>""",

    "logo-drreddys.svg": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">
  <rect width="100" height="100" rx="20" fill="#581c87"/>
  <text x="50" y="60" fill="#ffffff" font-size="14" font-weight="900" font-family="Arial, sans-serif" text-anchor="middle">Dr.Reddy's</text>
</svg>""",

    "logo-sutherland.svg": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">
  <rect width="100" height="100" rx="20" fill="#1e1b4b"/>
  <text x="50" y="60" fill="#38bdf8" font-size="11" font-weight="900" font-family="Arial, sans-serif" text-anchor="middle">SUTHERLAND</text>
</svg>""",

    "logo-exl.svg": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">
  <rect width="100" height="100" rx="20" fill="#09090b"/>
  <text x="50" y="62" fill="#22c55e" font-size="26" font-weight="900" font-family="Arial, sans-serif" text-anchor="middle">EXL</text>
</svg>""",

    "logo-wns.svg": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">
  <rect width="100" height="100" rx="20" fill="#047857"/>
  <text x="50" y="62" fill="#ffffff" font-size="24" font-weight="900" font-family="Arial, sans-serif" text-anchor="middle">WNS</text>
</svg>""",

    "logo-hexaware.svg": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">
  <rect width="100" height="100" rx="20" fill="#0284c7"/>
  <text x="50" y="60" fill="#ffffff" font-size="12" font-weight="900" font-family="Arial, sans-serif" text-anchor="middle">HEXAWARE</text>
</svg>""",

    "logo-coforge.svg": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">
  <rect width="100" height="100" rx="20" fill="#4338ca"/>
  <text x="50" y="60" fill="#ffffff" font-size="16" font-weight="900" font-family="Arial, sans-serif" text-anchor="middle">Coforge</text>
</svg>""",

    "logo-mphasis.svg": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">
  <rect width="100" height="100" rx="20" fill="#b91c1c"/>
  <text x="50" y="60" fill="#ffffff" font-size="15" font-weight="900" font-family="Arial, sans-serif" text-anchor="middle">Mphasis</text>
</svg>""",

    "logo-persistent.svg": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">
  <rect width="100" height="100" rx="20" fill="#ea580c"/>
  <text x="50" y="60" fill="#ffffff" font-size="13" font-weight="900" font-family="Arial, sans-serif" text-anchor="middle">Persistent</text>
</svg>""",

    "logo-dxc.svg": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">
  <rect width="100" height="100" rx="20" fill="#000000"/>
  <text x="50" y="62" fill="#e11d48" font-size="24" font-weight="900" font-family="Arial, sans-serif" text-anchor="middle">DXC</text>
</svg>""",

    "logo-bharatpe.svg": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">
  <rect width="100" height="100" rx="20" fill="#0284c7"/>
  <text x="50" y="50" fill="#ffffff" font-size="15" font-weight="900" font-family="Arial, sans-serif" text-anchor="middle">Bharat</text>
  <text x="50" y="72" fill="#38bdf8" font-size="15" font-weight="900" font-family="Arial, sans-serif" text-anchor="middle">Pe</text>
</svg>""",

    "logo-razorpay.svg": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">
  <rect width="100" height="100" rx="20" fill="#0c2340"/>
  <text x="50" y="60" fill="#3395ff" font-size="14" font-weight="900" font-family="Arial, sans-serif" text-anchor="middle">Razorpay</text>
</svg>"""
}

for name, svg_code in new_logos.items():
    with open(os.path.join(assets_dir, name), "w", encoding="utf-8") as f:
        f.write(svg_code)

print(f"Saved all {len(new_logos)} new corporate SVG logos to frontend/assets/!")
