# stretch pauses between paragraphs a little, write voice + word times
import json,numpy as np,subprocess,soundfile as sf
al=json.load(open('align.json'));T={};sr=48000
for n,a in al.items():
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',a['file'],'-f','f32le','-ac','1','-ar',str(sr),'-'],capture_output=True).stdout,np.float32)
    ts=[p[0] for p in a['t']];te=[p[1] for p in a['t']];out=[np.zeros(int(.22*sr),np.float32)];shift=.22;prev=0;k=0;w=[];e=[];ps=[]
    for i,c in enumerate(a['paras']):
        # cut in the middle of the silence before this paragraph
        if i:
            s=min((s for s in a['sil'] if s[0]<ts[k]+.12 and s[1]>ts[k]-.4),key=lambda s:abs(s[1]-ts[k]),default=None)
            assert s,(n,i,ts[k])
            cut=(s[0]+s[1])/2;gap=s[1]-s[0];add=max(0,.78-gap)
            out+= [x[int(prev*sr):int(cut*sr)],np.zeros(int(add*sr),np.float32)];shift+=int(add*sr)/sr;prev=cut
        ps.append(round(ts[k]+shift,3));w+=[round(q+shift,3) for q in ts[k:k+c]];e+=[round(q+shift,3) for q in te[k:k+c]];k+=c
    out.append(x[int(prev*sr):]);y=np.concatenate(out);sf.write(f'vo/v{n}.wav',y,sr)
    T[n]=dict(w=a['words'],t=w,e=e,p=ps,end=round(e[-1]+2.1,2));print(n,'end',T[n]['end'],'added',round(shift-.22,2))
json.dump(T,open('times.json','w'))
