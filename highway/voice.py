# Narration + soft synth bed for the highway short. Run from the repo root: python3 highway/voice.py OUTDIR
import json,sys,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
FPS,SR=30,24000;out=sys.argv[1]
S=[("hook","Highways are secretly tilted.",None),
("straight","In a curve, your car wants to keep going straight.",None),
("grip","On a flat road, only the grip of your tyres pulls you into the turn.",None),
("bank","So engineers bank the road. Now the road itself pushes you inward.",None),
("speed","At one special speed, you would need no sideways grip at all.",None),
("spiral","Curves also tighten gradually, in a spiral shape, so you turn the wheel smoothly.",None),
("crown","Even straight roads slope. The middle sits higher, so rain runs off the sides.",None),
("brake","Now double your speed. Your braking distance becomes four times longer.",None),
("jam","And in heavy traffic, one brake tap can ripple backwards, into a jam from nowhere.",None),
("end","All that physics, and it starts with a secret tilt.",None)]
k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin");scenes=[];audio=[]
for name,say,_ in S:
    s,sr=k.create(say,voice="am_michael",speed=1.08,lang="en-us")
    nz=np.where(np.abs(s)>0.01)[0];s=s[nz[0]:nz[-1]+1]
    n=round((len(s)/SR+0.3)*FPS);a=np.zeros(int(n*SR/FPS));a[:len(s)]=s[:len(a)]
    scenes.append(dict(name=name,cap=say,n=n,sp=len(s)/SR));audio.append(a)
a=np.concatenate(audio);m=np.zeros_like(a);beat=int(SR*.5);notes=[220,262,330,262,196,247,294,247]
for i in range(len(a)//beat):
    tt=np.arange(beat)/SR;m[i*beat:(i+1)*beat]=np.sin(2*np.pi*notes[i%8]*tt)*np.exp(-tt*6)*.05
sf.write(out+"/a.wav",np.clip(a+m,-1,1),SR);json.dump(scenes,open(out+"/scenes.json","w"))
print(len(a)/SR,[ (s["name"],s["n"]) for s in scenes])
