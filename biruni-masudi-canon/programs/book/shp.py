# pages of a PDF side by side: PY313 shp.py PDF NAME.png 1-5,113 [columns] [dpi]      -> scratch folder bfig/NAME.png
import sys, fitz
P=[]
for x in sys.argv[3].split(','): a,_,b=x.partition('-'); P+=range(int(a),int(b or a)+1)
c=int(sys.argv[4]) if len(sys.argv)>4 else 4; dpi=int(sys.argv[5]) if len(sys.argv)>5 else 70; d=fitz.open(sys.argv[1]); R=d[0].rect; r=-(-len(P)//c); q=fitz.open(); g=q.new_page(width=R.width*c,height=R.height*r)
for k,n in enumerate(P):
    if n<=len(d): x,y=k%c,k//c; g.show_pdf_page(fitz.Rect(x*R.width,y*R.height,(x+1)*R.width,(y+1)*R.height),d,n-1)
o='bfig/'+sys.argv[2]; g.get_pixmap(dpi=dpi).save(o); print(len(d),o)
