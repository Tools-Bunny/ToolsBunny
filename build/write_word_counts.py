#!/usr/bin/env python3
from pathlib import Path
from bs4 import BeautifulSoup
R=Path(__file__).resolve().parents[1]
lines=[]
for p in sorted(R.rglob('index.html')):
    soup=BeautifulSoup(p.read_text(), 'html.parser')
    if soup.main:
        count=len(soup.main.get_text(' ',strip=True).split())
        lines.append(f'{count}\t{p.relative_to(R)}')
(R/'build'/'seo_word_counts.txt').write_text('\n'.join(lines)+'\n')
print('Wrote build/seo_word_counts.txt')
