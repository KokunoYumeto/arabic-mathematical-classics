# headings that stand alone at the foot of a page; closing lines alone on a page: PY313 lonely.py PDF
import fitz, sys
d=fitz.open(sys.argv[1]); H=[]; C=[]
for i,p in enumerate(d,1):
    L=[]
    for b in p.get_text('dict')['blocks']:
        for l in b.get('lines',[]):
            t=''.join(s['text'] for s in l['spans']).strip()
            if t and 50<l['bbox'][1]<p.rect.height-62: L.append((l['bbox'][3],l['spans'][0]['font'],l['spans'][0]['size'],l['spans'][0]['color'],t))
    if not L: continue
    L.sort(); y,f,s,c,t=L[-1]
    if ('Bold' in f or f.endswith('-Bol') or 'bold' in f.lower()) and c not in (0,) and s>10.4: H.append((i,round(y),f[-14:],round(s,1),hex(c),t[:60]))
    if len(L)<=3: C.append((i,len(L),L[0][4][:80]))
print(len(d),'pages; headings at the foot:',len(H)); [print('  ',x) for x in H]; print('nearly empty:',C)
