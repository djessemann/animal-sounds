import subprocess,json,os,re
E='/home/claude/dl/esc/esc50/audio/'; B='/home/claude/dl/birds/'
# id: (src, start, dur or None, nd)
C={
 'dog':(E+'4-191687-A-0.wav',0,3.4,0),
 'cat':(E+'5-214759-B-5.wav',0,3.4,0),
 'cow':(E+'1-16568-A-3.wav',0,2.2,0),
 'pig':(E+'3-253084-B-2.wav',0.8,3.0,0),
 'sheep':(E+'2-119161-C-8.wav',0,2.0,0),
 'frog':(E+'1-15689-A-4.wav',0,3.0,0),
 'rooster':(E+'3-154957-A-1.wav',0,2.8,0),
 'duck':(B+'xc_196991.ogg',0,None,0),
 'owl':(B+'xc_520429.ogg',0,None,0),
 'cardinal':(B+'xc_179316.ogg',0,None,0),
 'bluejay':(B+'xc_116374.ogg',0,2.6,0),
 'chickadee':(B+'xc_323050.ogg',0,None,1),
 'robin':(B+'xc_464766.ogg',0,3.6,0),
 'crow':(B+'xc_114554.ogg',0,None,0),
 'dove':(B+'xc_153652.ogg',0,None,0),
 'loon':(B+'xc_436665.ogg',0,None,0),
 # turkey: xc_433074, 0.24-1.45s + 0.3s silence + 4.68-5.88s, 150 Hz highpass (see README)
 'turkey':('/home/claude/assets/src/turkey_gobble.wav',0,None,0),
 'horse':('/home/claude/assets/src/freesound_437110.mp3',10.6,1.9,0,'highpass=f=80,volume=8dB'),  # Freesound 437110 HQ preview, CC0
 'cricket':('/home/claude/assets/src/freesound_102576.mp3',0.2,3.0,0,'highpass=f=1500,volume=30dB,afftdn=nf=-40'),  # Freesound 102576 HQ preview, CC BY 3.0
 'bear':('/home/claude/assets/src/bear.ogg',0,3.6,0),
 'bee':('/home/claude/assets/src/bee.ogg',5.0,3.5,0),
 'elephant':('/home/claude/assets/src/elephant.ogg',0,None,0),
 'dolphin':('/home/claude/assets/src/dolphin_striped.mp3',4.5,5.0,0,'highpass=f=2500,afftdn=nf=-30'),
 'whale':('/home/claude/assets/src/whale.ogg',0.15,7.4,0),
}
out={}
for k,v in C.items():
    src,ss,dur,nd=v[:4]; pre=v[4] if len(v)>4 else None
    o=f'/home/claude/build/a/{k}.mp3'
    cmd=['ffmpeg','-v','error','-y','-ss',str(ss),'-i',src]
    if dur: cmd+=['-t',str(dur)]
    af=[pre] if pre else []
    if not nd:
        d=dur or float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',src],capture_output=True,text=True).stdout)-ss
        af.append(f'afade=t=in:d=0.01,afade=t=out:st={max(0,d-0.25):.2f}:d=0.25')
    if af: cmd+=['-af',','.join(af)]
    cmd+=['-ac','1','-ar','44100','-c:a','libmp3lame','-b:a','64k',o]
    subprocess.run(cmd,check=True)
    r=subprocess.run(['ffmpeg','-v','info','-i',o,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
    I=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',r)[-1]); P=float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS',r)[-1])
    g=-17-I; g=min(g,-1-P)   # target -17 LUFS, keep peaks under -1 dBFS
    out[k]={'gain':round(10**(g/20),3),'I':I,'P':P,'kb':os.path.getsize(o)//1024}
    print(k,out[k])
json.dump(out,open('/home/claude/build/gains.json','w'),indent=1)
