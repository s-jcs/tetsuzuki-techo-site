#!/usr/bin/env python3
"""Builds privacy.html and terms.html from the app repo's docs/*.md.

Usage: python3 build.py [path/to/tetsuzuki_techou]  (default: ../tetsuzuki_techou)
"""
import html, re, sys
from pathlib import Path

SRC = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent / 'tetsuzuki_techou') / 'docs'
PAGES = {'privacy.html': ('privacy-policy.md', 'プライバシーポリシー / Privacy policy'),
         'terms.html': ('terms.md', '利用規約 / Terms of use')}

def inline(t):
    t = html.escape(t)
    t = re.sub(r'(https?://[^\s）)<]+)', r'<a href="\1">\1</a>', t)
    return t.replace('\n', '<br>\n')

def convert(md):
    md = re.sub(r'<!--.*?-->', '', md, flags=re.S)
    out = []
    for block in [b.strip() for b in md.split('\n\n') if b.strip()]:
        if block.startswith('### '): out.append(f'<h3>{inline(block[4:])}</h3>')
        elif block.startswith('## '):
            lang = 'ja' if '日本語' in block else 'en'
            out.append(f'<h2 id="{lang}" lang="{lang}">{inline(block[3:])}</h2>')
        elif block.startswith('# '): out.append(f'<h1>{inline(block[2:])}</h1>')
        elif block.startswith('_') and block.endswith('_'): out.append(f'<p class="date">{inline(block[1:-1])}</p>')
        else: out.append(f'<p>{inline(block)}</p>')
    return '\n'.join(out)

for out, (src, title) in PAGES.items():
    body = convert((SRC / src).read_text())
    Path(__file__).with_name(out).write_text(f'''<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} — てつづき手帳</title>
<link rel="stylesheet" href="style.css">
</head>
<body>
<main>
<nav><a href="./">てつづき手帳</a> · <a href="#ja">日本語</a> · <a href="#en">English</a></nav>
{body}
</main>
</body>
</html>
''')
    print(out, body.count('<h3>'), 'sections')
