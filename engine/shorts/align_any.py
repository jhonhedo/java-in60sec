"""align_any.py <ep_dir>: word-align voice.mp3 to script.txt; falls back to chunking on pauses if the full pass fails."""
import sys, io, contextlib, subprocess, re
ep = sys.argv[1]
EXTRA = {'heres':'HH IH R Z','its':'IH T S','thats':'DH AE T S','whats':'W AH T S','dont':'D OW N T','cant':'K AE N T','wont':'W OW N T',
 'maptoint':'M AE P T UW IH N T','summingint':'S AH M IH NG IH N T','finalize':'F AY N AH L AY Z','springboot':'S P R IH NG B UW T',
 'objectmapper':'AA B JH EH K T M AE P ER','overridden':'OW V ER R IH D AH N','reassigned':'R IY AH S AY N D','classpath':'K L AE S P AE TH','findusers':'F AY N D Y UW Z ER Z','finduser':'F AY N D Y UW Z ER','ofnullable':'AH V N AH L AH B AH L','nullable':'N AH L AH B AH L','iterate':'IH T ER EY T','javac':'JH AA V AH S IY','flyer':'F L AY ER','javap':'JH AA V AH P IY','encapsulation':'IH N K AE P S AH L EY SH AH N','behaviour':'B IH HH EY V Y ER','async':'EY S IH NG K','completable':'K AH M P L IY T AH B AH L','explainer':'IH K S P L EY N ER','github':'G IH T HH AH B','gitdiagram':'G IH T D AY AH G R AE M','gitingest':'G IH T IH N JH EH S T','deepwiki':'D IY P W IH K IY','chatgpt':'CH AE T JH IY P IY T IY','repo':'R IY P OW','ai':'EY AY','balancers':'B AE L AH N S ER Z','overloaded':'OW V ER L OW D IH D','overloading':'OW V ER L OW D IH NG','actuator':'AE K CH UW EY T ER','env':'EH N V','wont':'W OW N T','int':'IH N T','couldnt':'K UH D AH N T','theyre':'DH EH R','concat':'K AA N K AE T','addint':'AE D IH N T','mains':'M EY N Z','spel':'S P EH L','metadata':'M EH T AH D EY T AH','nulls':'N AH L Z','hr':'EY CH AA R','comparator':'K AH M P EH R AH T ER','oh':'OW','theres':'DH EH R Z','overriding':'OW V ER R AY D IH NG','runtime':'R AH N T AY M','lam':'L AE M','jvm':'JH EY V IY EH M','pitfalls':'P IH T F AO L Z','pitfall':'P IH T F AO L','rollback':'R OW L B AE K','transactional':'T R AE N Z AE K SH AH N AH L','callbacks':'K AO L B AE K S','swimmer':'S W IH M ER','objectprovider':'AA B JH EH K T P R AH V AY D ER','doesnt':'D AH Z AH N T','config':'K AA N F IH G','yml':'Y AE M AH L','yaml':'Y AE M AH L','favourite':'F EY V ER IH T','refundable':'R IH F AH N D AH B AH L','payable':'P EY AH B AH L','microseconds':'M AY K R OW S EH K AH N D Z','json':'JH EY S AA N','mvc':'EH M V IY S IY','thymeleaf':'T AY M L IY F','apis':'EY P IY AY Z','restcontroller':'R EH S T K AH N T R OW L ER','orelse':'AO R EH L S','orelseget':'AO R EH L S G EH T','nullpointerexception':'N AH L P OY N T ER IH K S EH P SH AH N','autowired':'AO T OW W AY ER D','orderservice':'AO R D ER S ER V AH S'}
src = open('/home/claude/java-in60sec/engine/align.py').read()
src = src.replace("'jvm': 'JH EY V IY EH M',", "'jvm': 'JH EY V IY EH M', " + ''.join(f"'{k}':'{v}'," for k, v in EXTRA.items()))
def run(mp3, txt):
    buf = io.StringIO(); sys.argv = ['a', mp3, txt]
    with contextlib.redirect_stdout(buf): exec(compile(src, 'align', 'exec'), {'__name__': '__main__'})
    return [(w, float(t)) for w, t in (tok.rsplit('@', 1) for tok in buf.getvalue().split() if '@' in tok)]
try:
    words = run(f'{ep}/voice.mp3', f'{ep}/script.txt')
except Exception:
    lines = open(f'{ep}/script.txt').read().strip().split('\n')
    sil = subprocess.run(['ffmpeg', '-i', f'{ep}/voice.mp3', '-af', 'silencedetect=n=-38dB:d=0.3', '-f', 'null', '-'], capture_output=True, text=True).stderr
    ends = [float(x) for x in re.findall(r'silence_end: ([0-9.]+)', sil)]
    starts = [float(x) for x in re.findall(r'silence_start: ([0-9.]+)', sil)]
    cuts = [(s + e) / 2 for s, e in zip(starts, ends)]
    # pick the len(lines)-1 longest pauses as line breaks
    gaps = sorted(zip([e - s for s, e in zip(starts, ends)], cuts), reverse=True)[:len(lines) - 1]
    bounds = [0] + sorted(c for _, c in gaps) + [999]
    words = []
    for i, ln in enumerate(lines):
        a, b = bounds[i], bounds[i + 1]
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(a), '-to', str(b), '-i', f'{ep}/voice.mp3', '/tmp/_c.mp3'], check=True)
        open('/tmp/_c.txt', 'w').write(ln)
        try: words += [(w, a + t) for w, t in run('/tmp/_c.mp3', '/tmp/_c.txt')]
        except Exception as e: print('line', i, 'failed', file=sys.stderr)
print(' '.join(f'{w}@{t:.2f}' for w, t in words))
