from atlas import *
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.lines import Line2D
a,P,U,Z,w=get(243)
fig=plt.figure(figsize=(10,9.6),facecolor='#fcfbf7')
ax=fig.add_axes([.094,.145,.855,.694],facecolor='white')
navy='#172b40'
fig.text(.091,.946,'Which Witt orders occur together?',fontsize=23,weight='bold',color=navy)
fig.text(.093,.906,'903 exact pairs for finite ternary words of any length, with both orders at most 243',fontsize=12.7,color='#526579')
ax.set_xlim(-1,246);ax.set_ylim(-1,246)
ax.fill_between([0,121.5],[0,243],[243,243],color='#edfaf7',lw=0)
ax.set_xticks(list(range(0,217,27))+[243]);ax.set_yticks(ax.get_xticks())
ax.set_axisbelow(True)
ax.grid(color='#dee6e8',linewidth=.7)
ax.tick_params(length=0,pad=6,labelsize=10,colors='#3c5263')
for spine in ax.spines.values():spine.set_color('#c7d3d8')
ax.set_xlabel('First response order  d',labelpad=9,fontsize=13,color=navy)
ax.set_ylabel('First change after a zero  e',labelpad=10,fontsize=13,color=navy)
ax.plot([0,121.5],[0,243],color='#d78222',lw=1.4)
ax.plot([0,243],[0,243],ls='--',color='#95a6b8',lw=1.0)
for c,color,marker,sz,lab in [(1,'#097d70','o',11,'e > 2d     613 pairs'),(0,'#d87d10','D',14,'e = 2d     38 pairs'),(-1,'#364989','o',12,'e < 2d     252 pairs')]:
    pts=[(d,e) for d,e in P if max(d,e)<=243 and int(e>2*d)-int(e<2*d)==c]
    ax.scatter(*zip(*pts),c=color,s=sz,marker=marker,linewidths=0,alpha=.94,label=lab,zorder=4)
ax.legend(ncol=3,loc='lower center',bbox_to_anchor=(.49,1.008),frameon=False,fontsize=11,markerscale=1.6,borderaxespad=.1,labelcolor=navy)
ax.text(150,54,'All 252 points below the orange line\nhave e divisible by 6.',color='#364989',fontsize=11.5,linespacing=1.5)
ax.text(177,166,'e = d',color='#687e91',fontsize=10,rotation=39)
fig.text(.095,.041,'Each point represents a distinct pair. Its slope from the origin gives the reduced ratio.',color='#516578',fontsize=11.5)
fig.savefig('witt-pairs.png',dpi=175)
