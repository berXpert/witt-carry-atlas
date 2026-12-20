import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
fig,ax=plt.subplots(figsize=(12,6.35),dpi=160)
fig.subplots_adjust(left=0,right=1,top=1,bottom=0)
ax.set(xlim=(0,12),ylim=(0,6.35))
ax.axis('off')
navy='#162E44'; muted='#496477'; g='#056B60'; gold='#AA4615'; pale='#E7F5F2'; sand='#FFF0E4'
def text(x,y,s,sz=12,c=navy,weight='normal',ha='center',**kw):
    ax.text(x,y,s,ha=ha,va='center',fontsize=sz,color=c,fontweight=weight,**kw)
def box(x,y,w,label,d,e,r,col,bg):
    ax.add_patch(FancyBboxPatch((x-w/2,y-.68),w,1.36,boxstyle='round,pad=0.04,rounding_size=0.11',fc=bg,ec='none'))
    text(x,y+.40,label,13,col,'bold',family='DejaVu Sans Mono')
    text(x,y-.015,f'(d, e) = ({d}, {e})',12,navy)
    text(x,y-.43,'r = '+r,15,col,'bold')
def arrow(a,b,c,d,t,col,x,y):
    ax.annotate('',xy=(c,d),xytext=(a,b),arrowprops=dict(arrowstyle='-|>',lw=1.7,color=col,mutation_scale=14))
    text(x,y,t,11,col,'bold',bbox={'fc':'white','ec':'none','pad':1.5})
text(.46,5.91,'How a carry turns 2 into 9/4',24,navy,'bold','left')
text(.47,5.43,'At 1201 the two leading terms tie at degree 16. The next digit decides whether they cancel.',13,muted,'normal','left')
for x,s in [(1.7,'Tied orders'),(5.9,'First response changes'),(10.1,'After one more 1')]:
    text(x,4.85,s,12,muted,'bold')
box(1.7,2.98,2.52,'1201',8,16,'2',navy,'#EAF0F5')
for y,co,bg,d,e,r,r2,b in [(3.82,g,pale,18,54,'4/3','9/4','1'),(2.04,gold,sand,16,48,'3/2','2','2')]:
    box(5.9,y,2.75,'1201'+b,d,24,r,co,bg)
    box(10.1,y,2.75,'1201'+b+'1',24,e,r2,co,bg)
    arrow(3.02,2.98+(y-2.98)*.45,4.47,y,'digit '+b,co,3.72,2.98+(y-2.98)*.73)
    arrow(7.34,y,8.65,y,'digit 1',co,8,y)
ax.plot([.46,11.54],[1.05,1.05],color='#D1DEE4',lw=1)
text(.48,.57,'18 / 16  =  54 / 48  =  9 / 8',18,g,'bold','left')
text(11.51,.57,'Both paths end with d = 24, so the difference in e survives.',12,muted,'normal','right')
fig.savefig('nine-eighths.png',facecolor='white')
