import os

file_path = r"D:\bharat-job\scripts\rebuild_all_private_post_pages.py"
with open(file_path, "r", encoding="utf-8") as f:
    c = f.read()

# 1. Replace top path definitions
old_top = """# 1. Ensure all SVG logos are 1:1 square (viewBox="0 0 100 100")
assets_dir = r"D:\\bharat-job\\frontend\\assets"
os.makedirs(assets_dir, exist_ok=True)"""

new_top = """BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
assets_dir = os.path.join(BASE_DIR, "frontend", "assets")
os.makedirs(assets_dir, exist_ok=True)"""

c = c.replace(old_top, new_top)

# 2. Wrap square_logos generation in if __name__ == '__main__':
old_logo_save = """for name, svg_code in square_logos.items():
    with open(os.path.join(assets_dir, name), "w", encoding="utf-8") as f:
        f.write(svg_code)

print("Saved all square corporate SVG logos!")"""

new_logo_save = """def ensure_square_logos():
    for name, svg_code in square_logos.items():
        with open(os.path.join(assets_dir, name), "w", encoding="utf-8") as f:
            f.write(svg_code)"""

c = c.replace(old_logo_save, new_logo_save)

# 3. Replace bottom execution with if __name__ == '__main__':
old_bottom = """# 3. Load all jobs: Reliance (10) + Amazon (8) + Gig (15)
sys.path.append(r"D:\\bharat-job\\scripts")
from generate_all_reliance_jobs import all_reliance_jobs
from generate_all_amazon_jobs import all_amazon_jobs
from generate_all_gig_jobs import gig_jobs

all_jobs = all_reliance_jobs + all_amazon_jobs + gig_jobs
print(f"Total jobs to rebuild with Gov Identical UI: {len(all_jobs)}")

private_posts_dir = r"D:\\bharat-job\\frontend\\private-posts"
posts_dir = r"D:\\bharat-job\\frontend\\posts"

count = 0
for job in all_jobs:
    slug = job["slug"]
    html_page = render_gov_identical_page(job)

    # Write to frontend/private-posts/
    path1 = os.path.join(private_posts_dir, slug)
    with open(path1, "w", encoding="utf-8") as f:
        f.write(html_page)

    # Write mirror to frontend/posts/
    path2 = os.path.join(posts_dir, slug)
    with open(path2, "w", encoding="utf-8") as f:
        f.write(html_page)

    count += 1

print(f"Successfully rebuilt all {count} post pages in private-posts/ and posts/ with Government-Identical UI!")"""

new_bottom = """if __name__ == '__main__':
    ensure_square_logos()
    print("Saved all square corporate SVG logos!")
    
    scripts_dir = os.path.join(BASE_DIR, "scripts")
    if scripts_dir not in sys.path:
        sys.path.append(scripts_dir)
        
    from generate_all_reliance_jobs import all_reliance_jobs
    from generate_all_amazon_jobs import all_amazon_jobs
    from generate_all_gig_jobs import gig_jobs

    all_jobs = all_reliance_jobs + all_amazon_jobs + gig_jobs
    print(f"Total jobs to rebuild with Gov Identical UI: {len(all_jobs)}")

    private_posts_dir = os.path.join(BASE_DIR, "frontend", "private-posts")
    posts_dir = os.path.join(BASE_DIR, "frontend", "posts")
    os.makedirs(private_posts_dir, exist_ok=True)
    os.makedirs(posts_dir, exist_ok=True)

    count = 0
    for job in all_jobs:
        slug = job["slug"]
        html_page = render_gov_identical_page(job)

        # Write to frontend/private-posts/
        path1 = os.path.join(private_posts_dir, slug)
        with open(path1, "w", encoding="utf-8") as f:
            f.write(html_page)

        # Write mirror to frontend/posts/
        path2 = os.path.join(posts_dir, slug)
        with open(path2, "w", encoding="utf-8") as f:
            f.write(html_page)

        count += 1

    print(f"Successfully rebuilt all {count} post pages in private-posts/ and posts/ with Government-Identical UI!")"""

if old_bottom in c:
    c = c.replace(old_bottom, new_bottom)
    print("Successfully replaced bottom block!")
else:
    print("old_bottom not matched exactly, checking with normalized CRLF...")
    c = c.replace(old_bottom.replace("\n", "\r\n"), new_bottom)

with open(file_path, "w", encoding="utf-8") as f:
    f.write(c)

print("rebuild_all_private_post_pages.py is now fully cross-platform and safe for import!")
