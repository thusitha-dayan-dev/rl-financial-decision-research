"""Plot included saved aggregate evidence, without reading market payloads."""
import csv
import json
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parents[1]


def main():
    source = ROOT/'archive/research/dqn_comparison/double_dqn/btc/run/result.json'
    rows = json.loads(source.read_text(encoding='utf-8'))['rows']
    output = ROOT/'docs/assets'
    output.mkdir(exist_ok=True)
    table = []
    for seed in (42, 43, 44):
        for cost in (0, 1):
            cells = [r for r in rows if r['seed']==seed and r['cost']==cost]
            if len(cells)!=3 or {r['block'] for r in cells}!={1,2,3}:
                raise ValueError('Unexpected saved study layout')
            for agent in ('ppo','dqn'):
                if not all(r[agent]['steps']==19*1024 for r in cells):
                    raise ValueError('Mandate denominator does not match stream steps')
                table.append(dict(seed=seed,cost='Base' if cost==0 else 'Stress',agent=agent,
                                  mandates=57,mean_net_usdt=sum(r[agent]['net'] for r in cells)/57))
    with (output/'btc-comparison.csv').open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=list(table[0]));w.writeheader();w.writerows(table)
    plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11})
    fig, axes=plt.subplots(2,1,figsize=(8,9),sharey=True,layout='constrained')
    fig.set_facecolor('#f8fafc')
    for ax,cost in zip(axes,('Base','Stress')):
        ax.set_facecolor('#f8fafc')
        for offset,agent,label,color in [(-.19,'ppo','Recurrent PPO','#2563eb'),(.19,'dqn','Recurrent Double DQN','#e97936')]:
            values=[next(r['mean_net_usdt'] for r in table if r['seed']==seed and r['cost']==cost and r['agent']==agent) for seed in (42,43,44)]
            bars=ax.bar(np.arange(3)+offset,values,width=.36,label=label,color=color)
            ax.bar_label(bars,fmt='%.1f',padding=4,fontsize=10)
        ax.axhline(0,color='#334155',linewidth=1)
        ax.set(xticks=range(3),xticklabels=['Seed 42','Seed 43','Seed 44'],title=cost+' costs',ylim=(-190,15))
        ax.grid(axis='y',alpha=.15);ax.set_axisbelow(True)
        for side in ('top','right'):ax.spines[side].set_visible(False)
    axes[0].set_ylabel('Mean net USDT per reset mandate')
    axes[0].legend(loc='lower left',frameon=False,fontsize=9)
    axes[1].set_ylabel('Mean net USDT per reset mandate')
    fig.suptitle('BTC development evidence\nAll evaluation streams lost after costs',fontsize=16,fontweight='bold')
    fig.supxlabel('57 separately capitalized mandates per seed/cost\nReused development data • cash HOLD = 0',fontsize=11)
    fig.savefig(output/'btc-comparison.png',dpi=180)
    plt.close(fig)
    print('Wrote chart and derived CSV from saved result.json')


if __name__=='__main__':main()
