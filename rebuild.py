#!/usr/bin/env python3
from pathlib import Path
parts = sorted(Path('parts').glob('p*.txt'), key=lambda p: p.name)
data = ''.join(p.read_text(encoding='utf-8') for p in parts)
Path('game.html').write_text(data, encoding='utf-8')
print('Wrote game.html', len(data), 'chars from', len(parts), 'parts')
