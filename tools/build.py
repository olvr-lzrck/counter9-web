#!/usr/bin/env python3
"""Vytvorí presmerovania zo starých adries. Spusti po pridaní riadku do OLD: python3 tools/build.py"""
import os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
# stará adresa: nová adresa, obe od koreňa repozitára
OLD = {
    'privacy.html': 'counter9/privacy.html',
    'sukromie.html': 'counter9/sukromie.html',
    'podpora.html': 'counter9/podpora.html',
    'october-ridge-privacy.html': 'october-ridge/privacy.html',
    # Adresy zadané v App Store Connect z čias, keď sa repozitár volal counter9-web.
    'counter9-web/index.html': 'counter9/',
    'counter9-web/podpora.html': 'counter9/podpora.html',
    'counter9-web/privacy.html': 'counter9/privacy.html',
    'counter9-web/sukromie.html': 'counter9/sukromie.html',
}
# Keď sa repozitár bude volať olvr-lzrck.github.io, ostanú funkčné aj adresy s jeho terajším názvom.
for page in ('index.html', 'privacy.html', 'sukromie.html', 'podpora.html'):
    for game in ('counter9', 'october-ridge'):
        OLD[f'olvr-lzrck-web/{game}/{page}'] = f'{game}/' + ('' if page == 'index.html' else page)
    OLD[f'olvr-lzrck-web/{page}'] = '' if page == 'index.html' else 'counter9/' + page
OLD['olvr-lzrck-web/october-ridge-privacy.html'] = 'october-ridge/privacy.html'

for old, new in OLD.items():
    to = '../' * old.count('/') + new or './'
    path = os.path.join(ROOT, old)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>This page has moved</title>
<meta http-equiv="refresh" content="0; url={to}">
<meta name="robots" content="noindex">
</head>
<body>
<p><a href="{to}">This page has moved. Open the new address.</a></p>
</body>
</html>
''')
