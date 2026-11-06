import glob
import os

files = glob.glob(r"D:\bharat-job\frontend\private-posts\*.html")
mirror_files = glob.glob(r"D:\bharat-job\frontend\posts\*.html")

print(f"Total files in private-posts: {len(files)}")

all_good = True
for f in files:
    with open(f, "r", encoding="utf-8") as fp:
        content = fp.read()
    required = [
        "Download Notification PDF",
        "View PDF (No Download)",
        ("Apply Online Portal", "Applications Closed"),
        "Important Direct Official Links",
        "Vacancy Breakdown &amp; Educational Qualification",
        "Important Dates",
        "Application Fees",
        "Age Limits",
        "Key Job Responsibilities"
    ]
    for r in required:
        if isinstance(r, tuple):
            if not any(opt in content for opt in r):
                print(f"Missing '{r}' in {os.path.basename(f)}")
                all_good = False
        else:
            if r not in content:
                print(f"Missing '{r}' in {os.path.basename(f)}")
                all_good = False

    # Check unclosed tags (divs)
    open_divs = content.count("<div")
    close_divs = content.count("</div>")
    if open_divs != close_divs:
        print(f"Div mismatch in {os.path.basename(f)}: open={open_divs}, close={close_divs}")
        all_good = False

if all_good:
    print("SUCCESS: All private-posts verified 100% complete and div tags perfectly balanced!")

# Also check private-jobs.html
with open(r"D:\bharat-job\frontend\private-jobs.html", "r", encoding="utf-8") as f:
    feed = f.read()

open_divs = feed.count("<div")
close_divs = feed.count("</div>")
cards = feed.count("job-card")
print(f"private-jobs.html Div Balance -> open={open_divs}, close={close_divs}, diff={open_divs - close_divs}")
print(f"Total job cards rendered in private-jobs.html feed: {cards}")
