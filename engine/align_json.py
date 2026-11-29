"""Word-level alignment for long-form chapters -> JSON (same pocketsphinx method as align.py).
Usage: python3 align_json.py voice.mp3 script.txt out.json
Numbers are spoken as words (num2words); output is [[word, start_s, end_s], ...] in spoken order.
"""
import sys, re, json, subprocess
from pocketsphinx import Decoder
from num2words import num2words

EXTRA = {
    'arraylist': 'ER EY L IH S T', 'linkedlist': 'L IH NG K T L IH S T', 'hashmap': 'HH AE SH M AE P',
    'hashcode': 'HH AE SH K OW D', 'hashcodes': 'HH AE SH K OW D Z', 'thats': 'DH AE T S', 'lets': 'L EH T S',
    'xors': 'EH K S AO R Z', 'treenode': 'T R IY N OW D', 'containskey': 'K AH N T EY N Z K IY',
    'concurrenthashmap': 'K AH N K ER AH N T HH AE SH M AE P', 'cpu': 'S IY P IY Y UW', 'youll': 'Y UW L',
    'youre': 'Y UH R', 'youd': 'Y UW D', 'ill': 'AY L', 'isnt': 'IH Z AH N T', 'doesnt': 'D AH Z AH N T',
    'theres': 'DH EH R Z', 'heres': 'HH IY R Z', 'its': 'IH T S', 'well': 'W EH L', 'whos': 'HH UW Z',
    'buckets': 'B AH K AH T S', 'redblack': 'R EH D B L AE K', 'thread': 'TH R EH D', 'threadsafe': 'TH R EH D S EY F',
    'resizing': 'R IY S AY Z IH NG', 'resize': 'R IY S AY Z', 'resizes': 'R IY S AY Z IH Z',
    'bitwise': 'B IH T W AY Z', 'recompute': 'R IY K AH M P Y UW T', 'concurrency': 'K AH N K ER AH N S IY',
    'untreeify': 'AH N T R IY AH F AY', 'modulo': 'M AA JH AH L OW',
}

def spoken(text):
    text = text.replace("'", "").replace('-', ' ')
    out = []
    for tok in re.findall(r"[A-Za-z]+|\d[\d,]*(?:\.\d+)?(?:st|nd|rd|th)?", text):
        if tok[0].isdigit():
            m = re.match(r"([\d,\.]+)(st|nd|rd|th)?$", tok); n = m.group(1).replace(',', '')
            w = num2words(int(n), to='ordinal') if m.group(2) else num2words(float(n) if '.' in n else int(n))
            out += re.sub(r"[^a-z ]", " ", w.replace('-', ' ')).split()
        else: out.append(tok.lower())
    return out

mp3, script, out = sys.argv[1:4]
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', mp3, '-ac', '1', '-ar', '16000', '-f', 's16le', '-'],
                     capture_output=True, check=True).stdout
words = spoken(open(script).read())
d = Decoder(samprate=16000, loglevel='ERROR', bestpath=False)
missing = [w for w in sorted(set(words)) if d.lookup_word(w) is None and w not in EXTRA]
if missing: sys.exit('Unknown words, add to EXTRA: ' + ' '.join(missing))
for w in set(words):
    if d.lookup_word(w) is None: d.add_word(w, EXTRA[w], False)
d.set_align_text(' '.join(words))
d.start_utt(); d.process_raw(raw, full_utt=True); d.end_utt()
segs = [[s.word.split('(')[0], round(s.start_frame / 100, 2), round((s.end_frame + 1) / 100, 2)]
        for s in d.seg() if s.word not in ('<s>', '</s>', '<sil>')]
json.dump(segs, open(out, 'w'))
print(f'{out}: {len(segs)}/{len(words)} words, last at {segs[-1][1] if segs else None}s')
