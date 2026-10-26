with open('frontend/app.js', 'r', encoding='utf-8') as f:
    code = f.read()

target = """                } else if (currentCategory === 'results') {
                    if (status.includes('application open') && !title.includes('result') && !title.includes('marks') && !title.includes('scorecard') && !title.includes('merit list')) {
                        return;
                    }
                    if (!(c === 'results' || status.includes('result') || title.includes('result') || title.includes('marks') || title.includes('scorecard') || title.includes('merit list') || title.includes('cut off'))) {
                        return;
                    }
                }"""

replacement = """                } else if (currentCategory === 'results') {
                    const isSarkariResultSlug = (window.SARKARI_SLUG_ORDER && window.SARKARI_SLUG_ORDER.results && window.SARKARI_SLUG_ORDER.results.includes(j.id || j.slug));
                    if (!isSarkariResultSlug) {
                        if (status.includes('application open') && !title.includes('result') && !title.includes('marks') && !title.includes('scorecard') && !title.includes('merit list')) {
                            return;
                        }
                        if (!(c === 'results' || status.includes('result') || title.includes('result') || title.includes('marks') || title.includes('scorecard') || title.includes('merit list') || title.includes('cut off'))) {
                            return;
                        }
                    }
                }"""

if target in code:
    code = code.replace(target, replacement)
    with open('frontend/app.js', 'w', encoding='utf-8') as f:
        f.write(code)
    print("frontend/app.js updated: all SARKARI_SLUG_ORDER.results slugs allowed in results explorer tab")
else:
    print("Target not found in frontend/app.js")
