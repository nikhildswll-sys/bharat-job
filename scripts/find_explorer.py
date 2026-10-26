with open('d:/bharat-job/frontend/index.html', 'r', encoding='utf-8') as f:
    text = f.read()

target = 'id="allJobsExplorerSection"'
idx = text.find(target)
if idx != -1:
    end_idx = text.find('</section>', idx)
    print("Found section, starts at:", idx, "ends at:", end_idx)
    # Print 200 chars around end_idx
    print("Around end_idx:\n", repr(text[end_idx-50:end_idx+100]))
else:
    print("Target not found")
