"""Buduje teksty strony: angielskie wpisuje do HTML (atrybut data-t), pozostałe języki do assets/i18n.js.
Uruchom po każdej zmianie w narzedzia/teksty.py:  python3 narzedzia/buduj.py"""
import re, json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from teksty import T, LANGS
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAGES = ['index.html', 'gulpy/index.html']
norm = lambda s: re.sub(r'\s+', ' ', s.replace('’', "'").replace("class='grad'", 'class="grad"').replace('&amp;', '&')).strip()

def convert(s):
    # jednorazowo: data-pl -> data-t (szuka klucza po angielskim tekście)
    by_en = {norm(v['en']): k for k, v in T.items()}
    def el(m):
        tag, pre, post, inner = m.group(1), m.group(2), m.group(4), m.group(5)
        k = by_en.get(norm(inner))
        if not k: raise SystemExit('brak klucza dla: ' + inner[:80])
        return f'<{tag}{pre} data-t="{k}"{post}>{inner}</{tag}>'
    s = re.sub(r'<(\w+)([^>]*?)\sdata-pl="([^"]*)"([^>]*)>(.*?)</\1>', el, s, flags=re.S)
    def alt(m):
        k = by_en.get(norm(m.group(1)))
        if not k: raise SystemExit('brak klucza dla alt: ' + m.group(1))
        return f'alt="{m.group(1)}" data-t-alt="{k}"'
    s = re.sub(r'alt="([^"]*)" data-pl-alt="[^"]*"', alt, s)
    s = re.sub(r'<meta name="title-pl" content="[^"]*">', lambda m: '', s)
    return s

def fill(s):
    # wpisuje aktualny angielski tekst do każdego elementu z data-t
    s = re.sub(r'(<(\w+)[^>]*\sdata-t="(\w+)"[^>]*>)(.*?)(</\2>)', lambda m: m.group(1) + T[m.group(3)]['en'] + m.group(5), s, flags=re.S)
    s = re.sub(r'alt="[^"]*" data-t-alt="(\w+)"', lambda m: f'alt="{T[m.group(1)]["en"]}" data-t-alt="{m.group(1)}"', s)
    return s

for p in PAGES:
    f = os.path.join(ROOT, p); s = open(f, encoding='utf-8').read()
    if 'data-pl=' in s: s = convert(s)
    open(f, 'w', encoding='utf-8').write(fill(s))
data = {code: {k: v[code] for k, v in T.items() if code in v} for code, _ in LANGS if code != 'en'}
data['_langs'] = LANGS
open(os.path.join(ROOT, 'assets/i18n.js'), 'w', encoding='utf-8').write(
    '// Wygenerowane przez narzedzia/buduj.py z narzedzia/teksty.py. Nie edytuj ręcznie.\nwindow.I18N=' + json.dumps(data, ensure_ascii=False, separators=(',', ':')) + ';\n')
missing = [(k, c) for k, v in T.items() for c, _ in LANGS if c not in v]
print('gotowe;', 'brakujące tłumaczenia: ' + str(missing) if missing else 'wszystkie języki kompletne')
