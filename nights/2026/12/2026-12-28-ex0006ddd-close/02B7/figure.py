import matplotlib.pyplot as plt
import pandas as pd
d=pd.read_csv('examples.csv')
fig,axs=plt.subplots(1,2,figsize=(10,4.6))
fig.subplots_adjust(top=.70,bottom=.24,wspace=.24)
fig.text(.07,.90,'The same extra readings can help or hurt',fontsize=19,weight='bold',color='#142d40')
fig.text(.07,.825,'Complete performances across 1,024 paired noise draws per start',fontsize=12,color='#375269')
for ax,j,title in zip(axs,[72,610],['Start 72   ·   EI   ·   12108','Start 610   ·   DI   ·   12103']):
    x=d[d.j==j].set_index(['period','mult'])
    y=[x.loc[k,'wins'] for k in [(3,1),(1,1),(1,.5)]]
    ax.bar(range(3),y,color=['#536a81','#008376','#c47219'],width=.63)
    ax.set_xticks(range(3),['Every third\nstep','Every\nstep','Every step\nhalf gain'])
    ax.set_title(title,loc='left',fontweight='bold',fontsize=12,color='#142d40')
    ax.set_ylim(0,1240);ax.set_yticks([]);ax.spines[:].set_visible(False);ax.axhline(0,color='#90a6b9')
    ax.tick_params(length=0,pad=7,labelcolor='#314d62')
    for i,n in enumerate(y):ax.text(i,n+35,f'{n:,}',ha='center',weight='bold',color='#142d40')
fig.text(.07,.045,'Exploratory replay of two selected starts. Full gain was 0.50 for start 72 and 0.61 for start 610.',color='#375269',fontsize=10)
fig.savefig('EX0006DDD_02B7_Two_Surfers.png',dpi=175)
