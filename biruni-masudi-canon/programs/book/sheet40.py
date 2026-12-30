# overview sheets: PY313 sheet40.py PDF OUTFOLDER from to columns rows dpi
import sys, fitz, os
d=fitz.open(sys.argv[1]); O=sys.argv[2]; f,t,c,r,dpi=map(int,sys.argv[3:8]); R=d[0].rect; os.makedirs(O,exist_ok=True)
for s in range(f-1,min(t,len(d)),c*r):
    q=fitz.open(); g=q.new_page(width=R.width*c,height=R.height*r)
    for k in range(c*r):
        if s+k<min(t,len(d)): x,y=k%c,k//c; g.show_pdf_page(fitz.Rect(x*R.width,y*R.height,(x+1)*R.width,(y+1)*R.height),d,s+k)
    g.get_pixmap(dpi=dpi).save('%s/s%04d.png'%(O,s+1))
print(len(d))
