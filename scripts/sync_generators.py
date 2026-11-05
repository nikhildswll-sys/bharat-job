import os

# 1. Update scripts/generate_all_reliance_jobs.py
rel_path = r"D:\bharat-job\scripts\generate_all_reliance_jobs.py"
with open(rel_path, "r", encoding="utf-8") as f:
    c = f.read()

needle = "# Write all 10 post pages to BOTH frontend/private-posts/ AND frontend/posts/"
if needle in c:
    pre = c[:c.find(needle)]
    rep = """if __name__ == '__main__':
    from rebuild_all_private_post_pages import render_gov_identical_page
    dirs = [
        r"D:\\bharat-job\\frontend\\private-posts",
        r"D:\\bharat-job\\frontend\\posts"
    ]

    for d in dirs:
        os.makedirs(d, exist_ok=True)
        for job in all_reliance_jobs:
            filepath = os.path.join(d, job["slug"])
            html = render_gov_identical_page(job)
            with open(filepath, "w", encoding="utf-8") as f:
                f.write(html)
            print(f"Generated: {d} -> {job['slug']}")

    print("All 10 Reliance post pages successfully generated with Government-Identical UI!")
"""
    with open(rel_path, "w", encoding="utf-8") as f:
        f.write(pre + rep)
    print("Reliance script successfully guarded with if __name__ == '__main__'!")

# 2. Update scripts/generate_all_amazon_jobs.py
amz_path = r"D:\bharat-job\scripts\generate_all_amazon_jobs.py"
with open(amz_path, "r", encoding="utf-8") as f:
    c = f.read()

needle_amz = "# Generate files\nprivate_posts_dir"
if needle_amz not in c:
    needle_amz = "# Generate files\r\nprivate_posts_dir"

if needle_amz in c:
    pre = c[:c.find(needle_amz)]
    rep_amz = """if __name__ == '__main__':
    from rebuild_all_private_post_pages import render_gov_identical_page
    private_posts_dir = r"D:\\bharat-job\\frontend\\private-posts"
    posts_dir = r"D:\\bharat-job\\frontend\\posts"
    os.makedirs(private_posts_dir, exist_ok=True)
    os.makedirs(posts_dir, exist_ok=True)

    for job in all_amazon_jobs:
        html_content = render_gov_identical_page(job)
        
        # Save in frontend/private-posts
        path1 = os.path.join(private_posts_dir, job["slug"])
        with open(path1, "w", encoding="utf-8") as f:
            f.write(html_content)

        # Save mirror in frontend/posts
        path2 = os.path.join(posts_dir, job["slug"])
        with open(path2, "w", encoding="utf-8") as f:
            f.write(html_content)

    print(f"Generated {len(all_amazon_jobs)} Amazon India post pages with Government-Identical UI!")
"""
    with open(amz_path, "w", encoding="utf-8") as f:
        f.write(pre + rep_amz)
    print("Amazon script successfully guarded with if __name__ == '__main__'!")

# 3. Update scripts/ai_private_job_sync.py to use render_gov_identical_page
ai_sync_path = r"D:\bharat-job\scripts\ai_private_job_sync.py"
with open(ai_sync_path, "r", encoding="utf-8") as f:
    c = f.read()

# Replace build_post_html(job) to delegate to render_gov_identical_page(job)
if "def build_post_html(job):" in c:
    # We can import render_gov_identical_page
    target_start = c.find("def build_post_html(job):")
    # find next function def compile_pdf or def main
    target_end = c.find("def compile_pdf(", target_start)
    if target_end != -1:
        rep_func = """def build_post_html(job):
    from rebuild_all_private_post_pages import render_gov_identical_page
    return render_gov_identical_page(job)

"""
        c = c[:target_start] + rep_func + c[target_end:]
        with open(ai_sync_path, "w", encoding="utf-8") as f:
            f.write(c)
        print("ai_private_job_sync.py updated to use render_gov_identical_page!")

with open(r"D:\bharat-job\scripts\ai_private_job_sync.py", "r", encoding="utf-8") as f:
    c = f.read()

target_start = c.find("def build_post_html(job):")
target_end = c.find("def build_pdf_handout(", target_start)
if target_start != -1 and target_end != -1:
    rep_func = """def build_post_html(job):
    from rebuild_all_private_post_pages import render_gov_identical_page
    return render_gov_identical_page(job)

"""
    c = c[:target_start] + rep_func + c[target_end:]
    with open(r"D:\bharat-job\scripts\ai_private_job_sync.py", "w", encoding="utf-8") as f:
        f.write(c)
    print("ai_private_job_sync.py successfully updated to use render_gov_identical_page!")
