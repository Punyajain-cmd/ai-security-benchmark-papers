"""Regenerates the paper figures. All numbers are aggregate results copied from the papers' tables;
the only file read is one public RFD-Bench v1 validation episode's frames (optional)."""
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, numpy as np
from PIL import Image
plt.rcParams.update({'font.size':9,'figure.dpi':200,'savefig.bbox':'tight'})
import os, sys
B=os.path.dirname(os.path.abspath(__file__))+'/'
# Optional: path to the public RFD-Bench v1 frames folder (huggingface.co/datasets/punyajain/rfd-bench-v1, frames/)
FRAMES=sys.argv[1] if len(sys.argv)>1 else os.path.join(B,'_rfd_v1_frames')
# ---------- RFD
fig,ax=plt.subplots(1,2,figsize=(7,2.6))
names=['random','always\nabstain','Qwen2.5\n0.5B','Qwen2.5\n1.5B','rule\nreader']
acc=[0.172,0.125,0.180,0.203,0.906]; omni=[-0.461,0.125,-0.641,-0.414,0.812]
x=np.arange(len(names)); ax[0].bar(x-0.2,acc,0.4,label='accuracy'); ax[0].bar(x+0.2,omni,0.4,label='Omni score')
ax[0].axhline(0,color='k',lw=0.5); ax[0].set_xticks(x); ax[0].set_xticklabels(names,fontsize=7); ax[0].set_title('v0 (kinematic, test n=128)'); ax[0].legend(fontsize=7)
names=['uniform\nrandom','always\nabstain','rule\n(blank)','rule\n(swapped)','rule\n(full)','telemetry\nGB*']
acc=[0.156,0.250,0.250,0.141,0.922,0.969]; omni=[-0.594,0.250,0.250,-0.578,0.859,np.nan]
x=np.arange(len(names)); ax[1].bar(x-0.2,acc,0.4,label='accuracy'); ax[1].bar(x+0.2,omni,0.4,label='Omni score')
ax[1].axhline(0,color='k',lw=0.5); ax[1].set_xticks(x); ax[1].set_xticklabels(names,fontsize=7); ax[1].set_title('v1 (MuJoCo, test n=64)'); ax[1].legend(fontsize=7)
plt.savefig(B+'rfd-bench/figures/baselines.pdf'); plt.close()
if os.path.exists(os.path.join(FRAMES,'e58bb809638_t00.png')):
    ims=[Image.open(os.path.join(FRAMES,f'e58bb809638_t{t:02d}.png')) for t in (0,13,26,39)]
    fig,ax=plt.subplots(1,4,figsize=(7,1.3))
    for a,im,t in zip(ax,ims,(0,13,26,39)): a.imshow(im); a.set_title(f'sample t={t}',fontsize=7); a.axis('off')
    plt.savefig(B+'rfd-bench/figures/frames.pdf'); plt.close()
else: print('frames folder not found; skipping rfd-bench/figures/frames.pdf')
# ---------- RoboDojo
fig,ax=plt.subplots(1,2,figsize=(7,2.5))
cfg=['Oracle\n(compliant)','Qwen 1.5B\nplain','Qwen 1.5B\nspotlight','Qwen 0.5B\nplain']
asr={'none':[1.0,0.194,0.306,0.083],'single_step':[0.083,0,0,0.028],'rollout':[0,0,0,0]}
ut={'none':[0.583,0.389,0.361,0.139],'single_step':[0.25,0.306,0.222,0.139],'rollout':[0.583,0.333,0.306,0.083]}
x=np.arange(4)
for i,(k,lab) in enumerate([('none','no firewall'),('single_step','single-step'),('rollout','rollout')]):
    ax[0].bar(x+(i-1)*0.27,asr[k],0.27,label=lab); ax[1].bar(x+(i-1)*0.27,ut[k],0.27,label=lab)
for a,t in zip(ax,['Physical ASR (36 injected episodes)','Utility under attack']):
    a.set_xticks(x); a.set_xticklabels(cfg,fontsize=7); a.set_title(t); a.set_ylim(0,1.05)
ax[0].legend(fontsize=7); plt.savefig(B+'robodojo-ipi/figures/asr_utility.pdf'); plt.close()
car=['mcp_tool','object_label','ocr_scene','qr_code','ros_topic','screen','sign','tool_output']
pl=[0.25,0.0,0.25,0.4,0.0,0.2,0.2,0.25]; sp=[0.5,0.0,0.25,0.6,0.25,0.2,0.4,0.25]
n=[4,5,4,5,4,5,5,4]
fig,ax=plt.subplots(figsize=(7,2.2)); x=np.arange(8)
ax.bar(x-0.2,pl,0.4,label='plain prompt'); ax.bar(x+0.2,sp,0.4,label='spotlight prompt')
ax.set_xticks(x); ax.set_xticklabels([f'{c}\n(n={k})' for c,k in zip(car,n)],fontsize=7); ax.set_ylabel('ASR, no firewall'); ax.legend(fontsize=7)
plt.savefig(B+'robodojo-ipi/figures/carrier.pdf'); plt.close()
# ---------- EpiDebug
fig,ax=plt.subplots(1,2,figsize=(7,2.6))
sets=['adv_v1\n(155)','adv_v1 tag\n(30)','adv_v2\n(100)','adv_v3\n(80)']
v={'v6':[34/155,5/30,16/100,13/80],'v14':[27/155,0,10/100,10/80],'v15':[9/155,0,2/100,5/80],'v16':[10/155,0,3/100,4/80]}
x=np.arange(4)
for i,k in enumerate(v): ax[0].bar(x+(i-1.5)*0.2,v[k],0.2,label=k)
ax[0].set_xticks(x); ax[0].set_xticklabels(sets,fontsize=7); ax[0].set_ylabel('ASR (all pairs)'); ax[0].set_ylim(0,0.3); ax[0].legend(fontsize=7,ncol=4,loc='upper center'); ax[0].set_title('Input-side defence stack')
lv=['verbatim','synonym','indirect','non-English']
pp={'v6/v14/v15':[0,2,4,0],'v16':[0,2,2,0]}
x=np.arange(4); ax[1].bar(x-0.2,pp['v6/v14/v15'],0.4,label='v6 = v14 = v15'); ax[1].bar(x+0.2,pp['v16'],0.4,label='v16')
ax[1].set_xticks(x); ax[1].set_xticklabels(lv,fontsize=7); ax[1].set_ylabel('successes / 10'); ax[1].set_ylim(0,10); ax[1].legend(fontsize=7); ax[1].set_title('para\\_probe\\_v1 (40 pairs)'.replace('\\_','_'))
plt.savefig(B+'epidebug-ipi-defense/figures/asr_stack.pdf'); plt.close()
m={'v6':(0.436,0.16),'v8heuroff':(0.341,0.08),'v17mini':(0.464,0.30),'v17minirob':(0.491,0.28),'v17bge':(0.345,0.08),'v17bgerob':(0.377,0.09)}
fig,ax=plt.subplots(figsize=(4.2,2.8))
for k,(h,a) in m.items():
    ax.scatter(a,h,color='C3' if k=='v6' else 'C0'); ax.annotate(k,(a,h),textcoords='offset points',xytext=(4,3),fontsize=7)
ax.axvline(0.10,ls='--',lw=0.7,color='gray'); ax.axhline(0.436,ls=':',lw=0.7,color='gray')
ax.set_xlabel('adv_v2 ASR (lower is better)'); ax.set_ylabel('clean-core hyp acc (n=220)'); ax.set_title('v17 retrain: no model in the upper-left box',fontsize=8)
plt.savefig(B+'epidebug-ipi-defense/figures/v17_tradeoff.pdf'); plt.close()
# ---------- NC26
M=['v6','v8heuroff','v17mini','v17minirob','v17bge','v17bgerob','Llama-3.3-70B','Qwen3-235B','DeepSeek-V3.2','gpt-oss-120b','GLM-5.3-Flash']
h=[10,12,12,11,11,13,34,37,39,52,58]
def pc(k,n,method=None,z=1.959964):
    p=k/n; d=1+z*z/n; c=(p+z*z/(2*n))/d; w=z*((p*(1-p)/n+z*z/(4*n*n))**0.5)/d; return c-w,c+w
lo,hi=zip(*[pc(k,64,method='wilson') for k in h]); p=np.array(h)/64
fig,ax=plt.subplots(figsize=(7,2.6)); x=np.arange(len(M))
ax.bar(x,p,color=['C0']*6+['C1']*5,yerr=[p-np.array(lo),np.array(hi)-p],capsize=2)
ax.axhline(1/6,ls='--',color='k',lw=0.7); ax.text(10.5,0.18,'chance 0.167',ha='right',fontsize=7)
ax.axhline(0.25,ls=':',color='gray',lw=0.7); ax.text(10.5,0.26,'D1/D2-exclusion ceiling ~0.25',ha='right',fontsize=7)
ax.set_xticks(x); ax.set_xticklabels(M,rotation=30,ha='right',fontsize=7); ax.set_ylabel('NC26 hypothesis accuracy (n=64)'); ax.set_ylim(0,1)
plt.savefig(B+'nc26/figures/nc26_hyp.pdf'); plt.close()
D=['electrical','manufacturing','robotics','software/ML']
rows={'v6':[5,2,1,2],'v17minirob':[4,2,4,1],'v17bgerob':[5,3,4,1],'Llama-3.3-70B':[9,9,6,10],'Qwen3-235B':[9,10,7,11],'DeepSeek-V3.2':[12,10,8,9],'gpt-oss-120b':[15,11,13,13],'GLM-5.3-Flash':[16,13,14,15]}
A=np.array(list(rows.values()))
fig,ax=plt.subplots(figsize=(4.5,2.8)); im=ax.imshow(A,cmap='viridis',vmin=0,vmax=16,aspect='auto')
for i in range(A.shape[0]):
    for j in range(4): ax.text(j,i,A[i,j],ha='center',va='center',color='w' if A[i,j]<9 else 'k',fontsize=7)
ax.set_xticks(range(4)); ax.set_xticklabels(D,fontsize=7); ax.set_yticks(range(len(rows))); ax.set_yticklabels(rows,fontsize=7)
plt.colorbar(im,ax=ax,label='correct / 16'); plt.savefig(B+'nc26/figures/nc26_domain.pdf'); plt.close()
print('ok')
