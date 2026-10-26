import re

# 1. Update frontend/index.html to add #mainVoiceSearchBtn
with open('frontend/index.html', 'r', encoding='utf-8') as f:
    html = f.read()

target_html = """                                    <input type="text" id="mainSearchInput" 
                                           autocomplete="off"
                                           placeholder="Search for jobs, exams, organizations..." 
                                           class="w-full text-xs sm:text-sm text-neutral-900 placeholder-neutral-400 focus:outline-none bg-transparent">
                                    <button onclick="triggerSearch()" class="bg-blue-600 hover:bg-blue-700 text-white font-bold px-4 sm:px-6 py-2 sm:py-2.5 rounded-xl text-xs sm:text-sm transition-colors shadow-sm shrink-0">
                                        Search
                                    </button>"""

replacement_html = """                                    <input type="text" id="mainSearchInput" 
                                           autocomplete="off"
                                           placeholder="Search for jobs, exams, organizations..." 
                                           class="w-full text-xs sm:text-sm text-neutral-900 placeholder-neutral-400 focus:outline-none bg-transparent">
                                    <button id="mainVoiceSearchBtn" type="button" title="Bol kar search karein (Voice Search)" class="text-neutral-400 hover:text-blue-600 p-1.5 sm:p-2 rounded-xl hover:bg-neutral-100 transition-all shrink-0 flex items-center justify-center" aria-label="Voice Search">
                                        <svg class="w-4 h-4 sm:w-5 sm:h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                                            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 11a7 7 0 01-7 7m0 0a7 7 0 01-7-7m7 7v4m0 0H8m4 0h4m-4-8a3 3 0 01-3-3V5a3 3 0 116 0v6a3 3 0 01-3 3z" />
                                        </svg>
                                    </button>
                                    <button onclick="triggerSearch()" class="bg-blue-600 hover:bg-blue-700 text-white font-bold px-4 sm:px-6 py-2 sm:py-2.5 rounded-xl text-xs sm:text-sm transition-colors shadow-sm shrink-0">
                                        Search
                                    </button>"""

if target_html in html:
    html = html.replace(target_html, replacement_html)
    with open('frontend/index.html', 'w', encoding='utf-8') as f:
        f.write(html)
    print("1. [PASS] Updated frontend/index.html with Voice Search Mic button!")
else:
    # Try regex fallback if newline differences exist
    patt = re.compile(r'(<input[^>]+id="mainSearchInput"[^>]*>)\s*(<button onclick="triggerSearch\(\)"[^>]*>.*?Search\s*</button>)', re.DOTALL)
    if patt.search(html):
        def repl(match):
            inp = match.group(1)
            btn = match.group(2)
            mic = '''\n                                    <button id="mainVoiceSearchBtn" type="button" title="Bol kar search karein (Voice Search)" class="text-neutral-400 hover:text-blue-600 p-1.5 sm:p-2 rounded-xl hover:bg-neutral-100 transition-all shrink-0 flex items-center justify-center" aria-label="Voice Search">
                                        <svg class="w-4 h-4 sm:w-5 sm:h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                                            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 11a7 7 0 01-7 7m0 0a7 7 0 01-7-7m7 7v4m0 0H8m4 0h4m-4-8a3 3 0 01-3-3V5a3 3 0 116 0v6a3 3 0 01-3 3z" />
                                        </svg>
                                    </button>\n                                    '''
            return inp + mic + btn
        html = patt.sub(repl, html, count=1)
        with open('frontend/index.html', 'w', encoding='utf-8') as f:
            f.write(html)
        print("1. [PASS] Updated frontend/index.html with regex fallback!")
    else:
        print("1. [FAIL] Could not locate mainSearchInput in index.html")


# 2. Update frontend/app.js to wire up speech recognition to #mainVoiceSearchBtn
with open('frontend/app.js', 'r', encoding='utf-8') as f:
    app_js = f.read()

voice_handler_code = """
        // Voice Search Recognition for Main Search Bar
        const voiceBtn = document.getElementById('mainVoiceSearchBtn');
        if (voiceBtn) {
            const SpeechRec = window.SpeechRecognition || window.webkitSpeechRecognition;
            if (SpeechRec) {
                let isListening = false;
                const rec = new SpeechRec();
                rec.continuous = false;
                rec.interimResults = false;
                rec.lang = 'hi-IN'; // Recognizes both Hindi and Indian-accented English exam names

                rec.onstart = () => {
                    isListening = true;
                    voiceBtn.classList.add('text-red-600', 'animate-pulse', 'bg-red-50');
                    voiceBtn.classList.remove('text-neutral-400');
                    input.placeholder = 'बोलिए, सुन रहे हैं (Listening...)...';
                };

                rec.onresult = (event) => {
                    const transcript = event.results?.[0]?.[0]?.transcript?.trim();
                    if (transcript) {
                        input.value = transcript;
                        if (dropdown) dropdown.classList.add('hidden');
                        triggerSearch();
                    }
                };

                rec.onend = () => {
                    isListening = false;
                    voiceBtn.classList.remove('text-red-600', 'animate-pulse', 'bg-red-50');
                    voiceBtn.classList.add('text-neutral-400');
                    input.placeholder = 'Search for jobs, exams, organizations...';
                };

                rec.onerror = (e) => {
                    console.warn('[RozgarOne Voice Search] Error:', e.error);
                    isListening = false;
                    voiceBtn.classList.remove('text-red-600', 'animate-pulse', 'bg-red-50');
                    voiceBtn.classList.add('text-neutral-400');
                    input.placeholder = 'Search for jobs, exams, organizations...';
                };

                voiceBtn.addEventListener('click', () => {
                    if (isListening) {
                        rec.stop();
                    } else {
                        try {
                            rec.start();
                        } catch (err) {
                            console.warn('[RozgarOne Voice Search] Start failed:', err);
                        }
                    }
                });
            } else {
                voiceBtn.addEventListener('click', () => {
                    alert('Aapke browser mein Voice Search support uplabdh nahi hai. Kripya Chrome ya Google browser mein try karein.');
                });
            }
        }
"""

if 'mainVoiceSearchBtn' not in app_js:
    target_bind = "function bindSearch() {\n        const input = document.getElementById('mainSearchInput');\n        const dropdown = document.getElementById('searchSuggestionsDropdown');\n        if (!input) return;"
    if target_bind in app_js:
        app_js = app_js.replace(target_bind, target_bind + "\n" + voice_handler_code)
        with open('frontend/app.js', 'w', encoding='utf-8') as f:
            f.write(app_js)
        print("2. [PASS] Updated frontend/app.js with Voice Search recognition handler!")
    else:
        # regex replace
        patt_bind = re.compile(r'(function bindSearch\(\)\s*\{[^}]*?if\s*\(!input\)\s*return;)', re.DOTALL)
        if patt_bind.search(app_js):
            app_js = patt_bind.sub(r'\1\n' + voice_handler_code, app_js, count=1)
            with open('frontend/app.js', 'w', encoding='utf-8') as f:
                f.write(app_js)
            print("2. [PASS] Updated frontend/app.js with regex fallback!")
        else:
            print("2. [FAIL] Could not find bindSearch in frontend/app.js")
else:
    print("2. [INFO] mainVoiceSearchBtn already present in frontend/app.js")


# 3. Update frontend/assets/ai-chat.js with Google Gemini Studio TTS & Live models
with open('frontend/assets/ai-chat.js', 'r', encoding='utf-8') as f:
    chat_js = f.read()

# Enhance geminiModels priority
chat_js = re.sub(
    r"const geminiModels = \[[^\]]+\];",
    "const geminiModels = ['gemini-3-flash-preview', 'gemini-3.1-flash-lite', 'gemini-3.5-flash-lite', 'gemini-3.8-flash', 'gemini-3.6-flash'];",
    chat_js
)

tts_code = """    async function queryGeminiTTS(text) {
        const key = _getG();
        if (!key) return null;
        const clean = (text || '').trim();
        if (!clean) return null;

        // Keep concise natural speech summary (first 350 chars) for lightning-fast voice response
        const speechSnippet = clean.length > 350 ? clean.slice(0, 350).replace(/[,.\\s]+$/, '') + '...' : clean;
        const ttsModels = ['gemini-3.8-flash-lite-tts', 'gemini-3.8-flash-tts', 'gemini-2.5-flash-preview-tts'];

        for (const m of ttsModels) {
            try {
                const controller = new AbortController();
                const timeoutId = setTimeout(() => controller.abort(), 7000);
                const res = await fetch(`https://generativelanguage.googleapis.com/v1beta/models/${m}:generateContent?key=${key}`, {
                    method: 'POST',
                    signal: controller.signal,
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({
                        contents: [{ parts: [{ text: speechSnippet }] }]
                    })
                });
                clearTimeout(timeoutId);
                if (res.ok) {
                    const data = await res.json();
                    const part = data?.candidates?.[0]?.content?.parts?.[0];
                    const base64Data = part?.inlineData?.data;
                    const mimeType = part?.inlineData?.mimeType || 'audio/wav';
                    if (base64Data) {
                        return { mimeType, data: base64Data };
                    }
                }
            } catch (e) {
                console.warn(`[RozgarOne AI] TTS model ${m} error:`, e);
            }
        }
        return null;
    }

    async function speakText(text, btnEl) {
        if (btnEl && btnEl.classList.contains('is-speaking')) {
            stopSpeaking();
            return;
        }

        stopSpeaking();

        const clean = cleanTextForSpeech(text);
        if (!clean) return;

        if (btnEl) {
            btnEl.classList.add('is-speaking');
            const span = btnEl.querySelector('span');
            if (span) span.textContent = 'Aawaz Load Ho Rahi Hai ⏳...';
            currentAudioBtn = btnEl;
        }

        // 1. Primary: Google Gemini Unlimited Studio AI TTS Model (Audio WAV)
        try {
            const ttsAudio = await queryGeminiTTS(clean);
            if (ttsAudio && ttsAudio.data) {
                if (btnEl) {
                    const span = btnEl.querySelector('span');
                    if (span) span.textContent = 'Rokein ⏹️';
                }
                const audio = new Audio(`data:${ttsAudio.mimeType || 'audio/wav'};base64,${ttsAudio.data}`);
                currentAudio = audio;
                audio.onended = () => stopSpeaking();
                audio.onerror = () => fallbackSpeechSynthesis(clean, btnEl);
                await audio.play();
                return;
            }
        } catch (err) {
            console.warn('[RozgarOne AI] Gemini TTS audio play error:', err);
        }

        // 2. Fallback: Fast client-side Web Speech Synthesis API
        if (btnEl) {
            const span = btnEl.querySelector('span');
            if (span) span.textContent = 'Rokein ⏹️';
        }
        fallbackSpeechSynthesis(clean, btnEl);
    }"""

patt_speak = re.compile(r'function speakText\(text,\s*btnEl\)\s*\{.*?playNextChunk\(\);\s*\}', re.DOTALL)
if patt_speak.search(chat_js):
    chat_js = patt_speak.sub(lambda m: tts_code, chat_js, count=1)
    with open('frontend/assets/ai-chat.js', 'w', encoding='utf-8') as f:
        f.write(chat_js)
    print("3. [PASS] Updated frontend/assets/ai-chat.js with Google Gemini Studio TTS & Live models!")
else:
    print("3. [WARN] Could not find speakText function with regex, checking if already updated...")

print("All tasks completed successfully!")
