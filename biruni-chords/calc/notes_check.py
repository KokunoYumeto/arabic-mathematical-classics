# -*- coding: utf-8 -*-
"""notes_check.py : the formulas that our notes give, calculated with numbers (diameter 120; two pairs of arcs, angles in degrees).   Claude Opus 5.6 at effort max, 2 January 2027"""
from math import *
bad=0
def eq(name,x,y,tol=1e-9):
    global bad
    ok=abs(x-y)<=tol*max(1,abs(x),abs(y)); bad+=not ok; print('%-6s %-34s %.9f %.9f %s'%(name.split()[0],name,x,y,'' if ok else '<<<<<'))
d=120; r=60; crd=lambda a: d*sin(radians(a/2))
for A,B in ((72,40),(100,30)):      # arcs AB and BG
    a,b=crd(A),crd(B); AD=crd((A+B)/2); DB=crd((A-B)/2); AG=crd(A+B)
    AE=(a+b)/2; EB=(a-b)/2; DE=sqrt(AD**2-AE**2)
    eq('C008 first claim',DE**2+EB**2,DB**2); eq('C061 second claim',a*b+DB**2,AD**2)
    al,be=radians(A/2),radians(B/2); eq('C061 sines',sin(al)*sin(be)+sin((al-be)/2)**2,sin((al+be)/2)**2)
    # third claim: arc ADG with middle D, GB added: AB*BG+DG^2=DB^2
    G=A; x=B; eq('C090 third claim',crd(G+x)*crd(x)+crd(G/2)**2,crd(G/2+x)**2)
    ang=(A+B)/2; tri=lambda p,q,w: .5*p*q*sin(radians(w)); eq('C105 fourth claim',tri(AD,AD,180-ang)-tri(a,b,180-ang),DE*EB)
    # C140 triangle with sides p>q, base c
    p,q,c=a,b,AG; s=(a+b+AG)/2; area=tri(a,b,180-ang); eq('C145 Heron',sqrt(s*(s-a)*(s-b)*(s-AG)),area)
    DZ=sqrt(AD**2-(AG/2)**2); AZ=AG/2; EH=AE-AZ; KA=AZ-EB; GK=AZ+EB; eq('C147 EH',EH,s-AG); eq('C147 KA',KA,s-a); eq('C147 GK',GK,s-b); eq('C147 proportion',s*(s-AG)*(s-a)*(s-b),area**2)
    # the two arcs of chords a>b: rules
    a_,b_=AD,DB; al_,be_=(A+B)/2,(A-B)/2; S_,D_=crd(al_+be_),crd(al_-be_); eq('      sum',S_,a); eq('      difference',D_,b)
    KT=.5*(sqrt(d*d-b_*b_)-sqrt(d*d-a_*a_)); X=KT**2+((a_+b_)/2)**2; eq('C201 chord of half the sum',sqrt(X),crd((al_+be_)/2)); eq('C201 sum',sqrt(d*d-4*(r-X/d)**2),S_)
    eq('C203 half the sum',sqrt(((a_+b_)/2)**2+(sqrt((r+b_/2)*(r-b_/2))-sqrt((d*d-a_*a_)/4))**2),crd((al_+be_)/2))
    Y=KT**2+(a_-(a_+b_)/2)**2; eq('C205 difference',sqrt(d*d-(d-Y/r)**2),D_)
    BE=b_/r*sqrt(d*d-a_*a_)/2; eq('C209 sum',sqrt(a_*a_-(b_*b_-BE*BE))+BE,S_); eq('C209 difference',sqrt(a_*a_-(b_*b_-BE*BE))-BE,D_)
    p=a_*b_/d; eq('C212 sum',sqrt(a_*a_-p*p)+sqrt(b_*b_-p*p),S_); eq('C212 difference',sqrt(a_*a_-p*p)-sqrt(b_*b_-p*p),D_)
    p=b_/d*sqrt(d*d-a_*a_); eq('C215 difference',sqrt(p*p+a_*a_-b_*b_)-p,D_); eq('C216 sum',a_/d*sqrt(d*d-b_*b_)+b_/d*sqrt(d*d-a_*a_),S_)
    eq('C219 product',S_*D_,a_**2-b_**2); eq('C222 BE',(S_**2-(a_**2-b_**2))/(2*S_),(S_-D_)/2); c=D_; eq('C223 sum',c+(a_**2-b_**2-c*c)/c,S_)
    eq('C222 as it stands',S_-2*((a_**2-b_**2)/2/S_),S_-D_)
    # C226, C227, C229
    a1=crd(A); b1=sqrt(d*d-a1*a1); S=d+b1; eq('C226 diameter',S/2+(a1/2)**2/(S/2),d); eq('C226 chord',S/2-(a1/2)**2/(S/2),b1)
    a2=crd(B); S=b1+sqrt(d*d-a2*a2); eq('C227 greater',.5*(S+(a1*a1-a2*a2)/S),sqrt(d*d-a2*a2)); eq('C227 smaller',.5*(S-(a1*a1-a2*a2)/S),b1)
    S=a1+b1; eq('C229',S/2+sqrt(d*d/2-(S/2)**2),max(a1,b1))
    eq('C193',2*sqrt((d+a1)/2*(d-(d+a1)/2)),b1); eq('C195 double',2*a1/r*sqrt((d*d-a1*a1)/4),crd(2*A) if 2*A<=360 else 0); eq('C195 half',sqrt(((d-sqrt(d*d-a1*a1))/2)**2+(a1/2)**2),crd(A/2))
    # C155
    lam,mu=20,12; R=30; X1,X2,X3=(2*R*sin(radians(lam+k*mu)) for k in (0,1,2)); DBc=sqrt(X2**2-X3*X1); EB_=(X3-X1)/2; DE_=sqrt(DBc**2-EB_**2); eq('C155 diameter',DBc*X2/DE_,2*R)
    # C175
    Zb,u,v=10.,35.,70.; AZ_,AB_=Zb*sin(radians(u)),Zb*cos(radians(u)); DB_,DZ_=Zb*sin(radians(v)),Zb*cos(radians(v)); eq('C175',Zb*AZ_*DB_/(AB_*DB_+AZ_*DZ_),Zb/(1/tan(radians(u))+1/tan(radians(v))))
    # C177, C180
    h,dd=32.,16.; y=h/2+(dd/2)**2/(h/2); x_=h/2-(dd/2)**2/(h/2); eq('C177',y*y,x_*x_+dd*dd)
    AB,BZ,AH=50.,40.,30.; AE_=.5*(AB+(BZ**2-AH**2)/AB); eq('C180',AE_**2+AH**2,(AB-AE_)**2+BZ**2)
eq('C189',sqrt(r*r+r*r/4)-r/2,crd(36)); eq('C199',sqrt(r*r-r*(r*sqrt(2)-r)),crd(45)); eq('C169',pi*0+12*14/11,15+3/11)
# C138: greatest perimeter; C243: the calculation by trial with HM
eq('C138',3*sqrt(3)*r,3*crd(120))
for arc in (72,40,3):
    EH=crd(2*arc)/2; HD=sqrt(d*d-crd(2*arc)**2)/2; lo,hi=EH*2/3,EH
    f=lambda EM: (sqrt((EH-EM)**2+HD**2)+d)*(EH-EM)-EH*sqrt((EH-EM)**2+HD**2)
    for _ in range(200):
        m=(lo+hi)/2
        if f(m)>0: lo=m
        else: hi=m
    EM=(lo+hi)/2; FO=EM/2; EF=sqrt(r*r-FO*FO); AF=r-EF; AO=sqrt(d*AF); eq('C243 third of %d'%arc,AO,crd(arc/3)); eq('C245 EM is the chord of two thirds',EM,crd(2*arc/3)); print('       EM',EM,'AO',AO)
# C153 four-sided figure in the circle, arcs BG, GT, TA, AB
for W in ((50,70,130,110),):
    a,b,dd,c=(crd(w) for w in W); s=(a+b+c+dd)/2; P=[0]; 
    for w in W: P.append(P[-1]+w)
    pt=[(r*cos(radians(w)),r*sin(radians(w))) for w in P[:-1]]; A=abs(sum(pt[i][0]*pt[(i+1)%4][1]-pt[(i+1)%4][0]*pt[i][1] for i in range(4)))/2; eq('C148 four-sided',sqrt((s-a)*(s-b)*(s-c)*(s-dd)),A)
print('not equal:',bad)
