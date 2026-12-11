"""Regenerate the vocabulary block of a directory CLAUDE.md from templates/vocabulary.md.
Usage: python gen_block.py <vocabulary.md> <lang es|en> <target CLAUDE.md> [--demo]
Without --demo the demo-today key is left out (a real directory has no fixed today) and
write-mode is native. With --demo, write-mode is markdown and demo-today is kept."""
import re, sys
vocab, lang, target = sys.argv[1:4]
demo = '--demo' in sys.argv
col = 1 if lang == 'es' else 2
lines = []
for row in open(vocab, encoding='utf-8'):
    if not row.startswith('| `'):
        continue
    cells = [c.strip() for c in row.strip().strip('|').split('|')]
    key = cells[0].strip('`')
    val = cells[col]
    if val.startswith('`') and val.endswith('`'):
        val = val[1:-1]
    if key == 'demo-today' and not demo:
        continue
    if key == 'write-mode':
        val = 'markdown' if demo else 'native'
    lines.append(f'{key}: {val}')
block = '<!-- directorio-freelancers:vocabulary\nlang: ' + lang + '\n' + '\n'.join(lines) + '\n-->'
s = open(target, encoding='utf-8').read()
s2, n = re.subn(r'<!-- directorio-freelancers:vocabulary.*?-->', lambda m: block, s, flags=re.S)
assert n == 1, f'block not found in {target}'
open(target, 'w', encoding='utf-8', newline='\n').write(s2)
print(target, len(lines), 'keys')
