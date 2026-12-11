"""Builds the board page: embeds the neutral theme (src/theme.css) into the source and writes tablero/tablero.html.

Usage, from anywhere:
    python tablero/src/build_tablero.py [source.html] [theme.css] [output.html]

Defaults: src/tablero.src.html + src/theme.css -> tablero/tablero.html (paths next to this script).
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
src = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'tablero.src.html')
theme = sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, 'theme.css')
out = sys.argv[3] if len(sys.argv) > 3 else os.path.join(os.path.dirname(HERE), 'tablero.html')

html = open(src, encoding='utf-8').read()
css = open(theme, encoding='utf-8').read()
assert '/*THEME*/' in html, 'the source has no /*THEME*/ placeholder'
html = html.replace('/*THEME*/', css, 1)
for bad in ('\u2014', '\u2013'):
    assert bad not in html, 'em dash or en dash in the page: U+%04X' % ord(bad)
open(out, 'w', encoding='utf-8', newline='\n').write(html)
print('ok', out, len(html))
