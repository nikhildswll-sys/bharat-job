# -*- coding: utf-8 -*-
game_pill = '''                    <a href="https://playzoragame.online" target="_blank" rel="noopener noreferrer" class="bg-gradient-to-r from-amber-500 to-rose-500 hover:from-amber-600 hover:to-rose-600 text-white font-black px-2.5 py-1.5 rounded-lg text-xs flex items-center gap-1 shadow-sm">
                        <span>🎮</span> Game Zone
                    </a>
                </nav>'''

for fn in ['frontend/trending.html', 'frontend/closing-soon.html']:
    with open(fn, 'r', encoding='utf-8') as f:
        txt = f.read()
    txt = txt.replace('Bharat Job', 'RozgarOne')
    txt = txt.replace('</nav>', game_pill, 1)
    with open(fn, 'w', encoding='utf-8') as f:
        f.write(txt)
    print(f"Updated {fn}")
