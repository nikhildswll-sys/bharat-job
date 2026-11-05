import os
import sys
import json
import time

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FRONTEND_DIR = os.path.join(BASE_DIR, "frontend")
PUBLIC_DIR = os.path.join(BASE_DIR, "public")
CARDS_DIR_FRONTEND = os.path.join(FRONTEND_DIR, "assets", "cards")
CARDS_DIR_PUBLIC = os.path.join(PUBLIC_DIR, "assets", "cards")
MASTER_INDEX_FILE = os.path.join(BASE_DIR, "data", "master_index.json")

sys.path.insert(0, BASE_DIR)
import telegram_poster

def generate_cards_for_priority_posts(max_posts=150):
    os.makedirs(CARDS_DIR_FRONTEND, exist_ok=True)
    os.makedirs(CARDS_DIR_PUBLIC, exist_ok=True)

    if not os.path.exists(MASTER_INDEX_FILE):
        print("[-] Master index not found.")
        return 0

    with open(MASTER_INDEX_FILE, "r", encoding="utf-8") as f:
        posts = json.load(f)

    print(f"[*] Generating Google Discover & Social HD Banner Cards for top {max_posts} priority posts...")
    generated = 0
    t0 = time.time()

    for p in posts[:max_posts]:
        slug = p.get("slug") or p.get("id")
        if not slug:
            continue

        out_frontend = os.path.join(CARDS_DIR_FRONTEND, f"{slug}.jpg")
        out_public = os.path.join(CARDS_DIR_PUBLIC, f"{slug}.jpg")

        # Skip if already exists and non-empty
        if os.path.exists(out_frontend) and os.path.getsize(out_frontend) > 20000:
            if not os.path.exists(out_public):
                try:
                    import shutil
                    shutil.copy(out_frontend, out_public)
                except Exception:
                    pass
            continue

        try:
            ok = telegram_poster.generate_post_banner_card(p, out_frontend)
            if ok and os.path.exists(out_frontend):
                import shutil
                shutil.copy(out_frontend, out_public)
                generated += 1
                if generated % 25 == 0:
                    print(f"  [+] Generated {generated} cards...")
        except Exception as e:
            print(f"  [-] Failed generating card for {slug}: {e}")

    t1 = time.time()
    print(f"[SUCCESS] Total {generated} fresh Discover/Social Cards generated in {t1 - t0:.1f}s.")
    return generated

if __name__ == "__main__":
    generate_cards_for_priority_posts()
