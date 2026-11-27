import json,numpy as np,subprocess
def load(f,sr=44100):
    raw=subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout
    return np.frombuffer(raw,dtype=np.float32)
G=json.load(open('/home/claude/build/gains.json'))
for k in G:
    x=load(f'/home/claude/build/a/{k}.mp3'); n=220
    fr=np.abs(x[:len(x)//n*n]).reshape(-1,n).max(1)
    i=int(np.argmax(fr>0.06*fr.max())); G[k]['off']=0 if k=='whale' else round(max(0,i*n/44100-0.02),3)
    print(k,G[k]['off'],end='; ')
json.dump(G,open('/home/claude/build/gains.json','w'),indent=1)
