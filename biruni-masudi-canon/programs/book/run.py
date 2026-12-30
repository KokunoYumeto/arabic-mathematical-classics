# sets the book: python -B -X utf8 run.py [tex|tex_en] [passes] [seconds]; one LaTeX at a time, below normal priority; prints errors, pages, warnings
import re, subprocess, sys, time; from pathlib import Path
T = Path(__file__).resolve().parent / (sys.argv[1] if len(sys.argv) > 1 else 'tex'); n = int(sys.argv[2]) if len(sys.argv) > 2 else 1; lim = int(sys.argv[3]) if len(sys.argv) > 3 else 900; J = 'canon-of-masud'
for i in range(n):
    t = time.time(); p = subprocess.Popen(['pdflatex', '-interaction=nonstopmode', '-file-line-error', J + '.tex'], cwd=T, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, stdin=subprocess.DEVNULL, creationflags=0x4000)
    try: p.wait(lim)
    except subprocess.TimeoutExpired: p.kill(); print('stopped after', lim, 'seconds')
    L = (T / (J + '.log')).read_text(encoding='utf-8', errors='replace'); E = re.findall(r'(?m)^(?:\./)?[\w-]+\.tex:\d+: .*', L); print('pass', i + 1, round(time.time() - t), 's', re.findall(r'Output written on .*?\((\d+ pages, \d+ bytes)', L.replace('\n', '')), 'errors', len(E)); print('\n'.join(dict.fromkeys(E[:12])))
    if E and i == 0 and '--on' not in sys.argv: break
o = [float(x) for x in re.findall(r'Overfull \\hbox \(([\d.]+)pt', L)]; print('lines too wide', len(o), 'over 3 pt:', sum(x > 3 for x in o), sorted(o)[-8:]); v = [float(x) for x in re.findall(r'Overfull \\vbox \(([\d.]+)pt', L)]; print('pages too high', len(v), sorted(v)[-5:]); print('undefined', len(set(re.findall(r'(?:Reference|name\{)[^\n]*undefined|has been referenced but does not exist', L))), len(re.findall('multiply', L)))
