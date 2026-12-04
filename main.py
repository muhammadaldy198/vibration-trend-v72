import os, json;
a, b= zip(*[p for p in zip(*json.load(open(os.environ.get('MAKEFUN_INPUT_DIR', '/input')+'/'+os.listdir(os.environ.get('MAKEFUN_INPUT_DIR', '/input'))[0])).values()) if p[-1]>.2]);
k= len(b)//4;
n= [sorted(p)[k//2]for p in zip(*[iter(b)]*k)];
i=k*n.index(sorted(n)[-1])+k//2;
while b[i]> sorted(n)[-1]**.1*n[0]**.9: i-=1;
open(os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')+'/'+os.listdir(os.environ.get('MAKEFUN_INPUT_DIR', '/input'))[0][:-2]+'out','w').write(json.dumps(dict(onset_time=None if a[-1]<a[0]+14 or sorted(n)[-1]<1.1*n[0]else a[i], label='insufficient_data'if a[-1]<a[0]+14 else'no_change'if sorted(n)[-1]<1.1*n[0]else'spike_recovery'if n[-1]<.8* sorted(n)[-1]else'sustained_rise'if n[-1]>1.2*n[-2]else'step_stable')))