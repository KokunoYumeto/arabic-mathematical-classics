# how many objects and values a PDF holds (Hexagon's preview passed 1.32 million values and failed at 1.65 million): PY313 values.py PDF
import fitz, re, sys
d=fitz.open(sys.argv[1]); n=d.xref_length(); v=0; K={}
for x in range(1,n):
    try: o=d.xref_object(x,compressed=True)
    except Exception: continue
    k=len(re.findall(r'/[^\s/<>\[\]()]+|\d+ \d+ R|[-+]?\d*\.?\d+|\((?:[^()\\]|\\.)*\)|<[0-9A-Fa-f]*>|true|false|null|\[|<<',o)); v+=k; t=re.search(r'/Type\s*/(\w+)',o); s=re.search(r'/Subtype\s*/(\w+)',o); q=(t[1] if t else '')+'/'+(s[1] if s else ''); a=K.get(q,(0,0)); K[q]=(a[0]+1,a[1]+k)
print(len(d),'pages',n,'objects',v,'values'); [print('  ',q,c) for q,c in sorted(K.items(),key=lambda x:-x[1][1])[:9]]
