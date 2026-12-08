"""Crea timing.json y words.json (los lee la página) a partir de voice.wav, durs.json y guion.txt."""
import json, timing as T
segs = [{'i': i, 'start': round(T.starts[i], 3), 'end': round(T.starts[i] + T.durs[i] - 0.3, 3)} for i in range(len(T.durs))]
json.dump({'segs': segs, 'total': round(T.TOTAL, 3)}, open('timing.json', 'w'))
json.dump([{'w': w, 't0': round(a, 3), 't1': round(b, 3), 'p': i} for a, b, w, i in T.words], open('words.json', 'w'), ensure_ascii=False)
print('total', round(T.TOTAL, 3))
