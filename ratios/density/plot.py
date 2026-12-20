"""Static interval diagram and exact finite-depth data. Requires matplotlib."""
from mesh import *
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from matplotlib.collections import LineCollection
import numpy as np
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':12,'text.color':'#142D3B'})
navy='#142D3B'; muted='#4D6472'; teal='#067971'; orange='#CC5A24'; pale='#EDF2F3'
fig=plt.figure(figsize=(10,7.4),dpi=175,facecolor='white')
def title(x,y,txt,**kw):
    fig.text(x,y,txt,**kw)
title(.045,.934,'How seven blocks fill the ratio interval',fontsize=21,weight='bold')
title(.045,.883,'Bars show limiting ranges. G1 requires an input above 11/6.',fontsize=13,color=muted)
ax=fig.add_axes([.09,.645,.83,.195])
ax.set_xlim(float(X),2);ax.set_ylim(-.38,2.12);ax.axis('off')
for name in blocks:
    isg=name[0]=='G'; n=int(name[1])
    a,b=sorted((float(value(name,X if name!='G1' else Q(11,6))),float(value(name,Y))))
    c=[teal,'#135868'][n%2] if not isg else [orange,'#A43D18'][n%2]
    yy=.12 if isg else 1.04
    ax.add_patch(Rectangle((a,yy),b-a,.72,color=c,lw=0))
    ax.text((a+b)/2,yy+.36,name,ha='center',va='center',color='white',fontsize=11.5,weight='bold')
    for v,anchor in [(a,'left'),(b,'right')]:
        if anchor=='right' and name not in ['F4','G1']:continue
        num=Q(v).limit_denominator(100)
        ax.text(v, yy-.13 if isg else yy+.85,str(num),fontsize=11,ha=('right' if name=='F4' and anchor=='left' else 'left' if name=='F4' else 'center'),va='top' if isg else 'bottom')
ax.plot([float(Q(54,31)),1.75],[.94,.94],lw=2,color=navy)
ax.text(float(X),.41,'F4 and G3 overlap from 54/31 to 7/4.',va='center',color=muted,fontsize=11.5)
title(.045,.55,'Inside the original interval',fontsize=17,weight='bold')
title(.045,.502,'Each mark is a distinct ratio reached from 12 using at most the indicated number of blocks.',fontsize=11.5,color=muted)
ax=fig.add_axes([.135,.123,.58,.32])
a,b=I
ax.set_xlim(float(a),float(b));ax.set_ylim(-.55,4.61);ax.axis('off')
arr=[Q(3,2)]
for depth in range(1,8):
    arr=advance(arr)
    if depth<3:continue
    N,h,l,r=stats(arr,a,b)
    pts=[float(p) for p in arr if a<p<b]
    y=7-depth
    ax.add_patch(Rectangle((float(a),y-.30),float(b-a),.60,color=pale,lw=0))
    ax.add_collection(LineCollection([[(p,y-.3),(p,y+.3)] for p in pts],colors=teal,linewidths=.92 if depth<6 else .55))
    ax.plot([float(l),float(r)],[y-.33]*2,c=orange,lw=2.8,solid_capstyle='butt')
    for x,label,col in [(-.045,str(depth),navy),(1.19,f'{N:,}',navy),(1.46,f'{float(100*h/(b-a)):.2f}%',orange)]:
        ax.text(x,y,label,ha='right',va='center',transform=ax.get_yaxis_transform(),color=col)
for x,lab,c in [(-.045,'Blocks',muted),(1.19,'Ratios',muted),(1.46,'Max gap',orange)]:
    ax.text(x,4.66,lab,transform=ax.get_yaxis_transform(),ha='right',weight='bold',color=c,fontsize=11)
for p,lab in [(a,'80/51'),(Q(79,50),'1.58'),(Q(159,100),'1.59'),(b,'8/5')]:
    ax.text(float(p),-.84,lab,ha='center',fontsize=11,color=muted)
title(.045,.027,'The largest empty stretch is measured as a percentage of the width of [80/51, 8/5].',color=muted,fontsize=11)
fig.savefig('ratio-coverage.png')
