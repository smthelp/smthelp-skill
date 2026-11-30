"""QC contact sheet: one frame per shot item from the zh cut -> qc_<ID>.jpg. LOOK at every sheet (logos, faces, captions, black bars).
Usage (inside batch dir): python3 <skill>/scripts/qc.py V001 V002 ..."""
import json,sys,subprocess,glob
P=json.load(open('plan.json'))
for vid in sys.argv[1:]:
    f=glob.glob(f'out/{vid}-*-zh-9x16.mp4')[0]; t=0; ts=[]
    for s in P[vid]:
        n=max(1,len(s['items'])); dd=s['dur']/n
        for k in range(n): ts.append(t+dd*(k+0.5))
        t+=s['dur']
    ins=[];
    for i,x in enumerate(ts):
        subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{x:.2f}','-i',f,'-frames:v','1','-vf','scale=200:356','-update','1',f'/tmp/q{i:02d}.png'])
        ins+=['-i',f'/tmp/q{i:02d}.png']
    n=len(ts); cols=10
    lay='|'.join(f'{(k%cols)*200}_{(k//cols)*356}' for k in range(n))
    subprocess.run(['ffmpeg','-v','error','-y']+ins+['-filter_complex',''.join(f'[{k}]' for k in range(n))+f'xstack=inputs={n}:layout={lay}:fill=black','-frames:v','1','-update','1',f'qc_{vid}.jpg'])
    print(vid,n)
