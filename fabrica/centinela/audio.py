"""Banda sonora del Centinela: música (Jingle Bells, 1857, dominio público) con FluidR3, efectos sintetizados y la voz."""
import numpy as np,subprocess,os,wave,mido
RAIZ=os.environ.get('CENT_W','/home/user/w/');SR=48000;DUR=27.2;N=int(DUR*SR);rng=np.random.default_rng(7)
SF='/usr/share/sounds/sf2/FluidR3_GM.sf2'
pista=lambda:np.zeros((N+SR*3,2))
def pon(m,s,t,g=1.,pan=0):
    i=int(t*SR);s=np.atleast_2d(s.T).T
    if s.shape[1]==1:s=np.c_[s*(1-max(0,pan)),s*(1+min(0,pan))]
    n=min(len(s),len(m)-i);m[i:i+n]+=s[:n]*g
def ruido(d):return rng.standard_normal(int(d*SR))
def filtro(x,lo,hi):
    F=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/SR);F*=1/(1+(lo/np.maximum(f,1))**4)*1/(1+(f/hi)**4);return np.fft.irfft(F,len(x))
T=lambda d:np.arange(int(d*SR))/SR
env=lambda t,a,d:np.minimum(1,t/a)*np.exp(-t/d)
def midi(notas,prog,bpm,vel=90,canal=0,gana=1.):
    """notas: [(inicio en tiempos, duración, nota MIDI)] -> audio"""
    mf=mido.MidiFile(ticks_per_beat=480);tr=mido.MidiTrack();mf.tracks.append(tr);tr.append(mido.MetaMessage('set_tempo',tempo=mido.bpm2tempo(bpm)));tr.append(mido.Message('program_change',program=prog,channel=canal))
    ev=[]
    for a,d,n in notas:ev+=[(a,1,n),(a+d,0,n)]
    ev.sort(key=lambda e:(e[0],e[1]));u=0
    for a,on,n in ev:tr.append(mido.Message('note_on' if on else 'note_off',note=n,velocity=vel if on else 0,time=int((a-u)*480),channel=canal));u=a
    mf.save('/tmp/m.mid');subprocess.run(['fluidsynth','-ni','-q','-r',str(SR),'-g','.8','-F','/tmp/m.wav',SF,'/tmp/m.mid'],check=True,capture_output=True)
    w=wave.open('/tmp/m.wav');x=np.frombuffer(w.readframes(w.getnframes()),np.int16).reshape(-1,2)/32768;return x/max(1e-6,np.abs(x).max())*gana
# ---- melodías (mayor = estribillo; menor = de puntillas)
E,F,G,C,D_=64,65,67,60,62
EST=[(0,1,E),(1,1,E),(2,2,E),(4,1,E),(5,1,E),(6,2,E),(8,1,E),(9,1,G),(10,1.5,C),(11.5,.5,D_),(12,4,E),(16,1,F),(17,1,F),(18,1.5,F),(19.5,.5,F),(20,1,F),(21,1,E),(22,1,E),(23,.5,E),(23.5,.5,E),(24,1,G),(25,1,G),(26,1,F),(27,1,D_),(28,4,C)]
menor=lambda l:[(a,d,{64:63}.get(n,n)) for a,d,n in l]
bajo=lambda n,men=False:[(i*2,.9,(48 if (i//2)%4 in(0,1,3) else 53) if i%2==0 else 55-0) for i in range(n)]
mus=pista()
# B: intriga, C: puntillas con pizzicato y fagot
x=midi([(0,.4,48),(2,.4,51),(4,.4,48),(6,.4,43)],45,110,80);pon(mus,x,3.1,.30)
bp=132;q=60/bp
pz=midi([(a,.3,n) for a,_,n in menor(EST[:12])],45,bp,95);pon(mus,pz[:int(4.5*SR)],7.2,.42)
fg=midi([(a,.35,n-12) for a,_,n in [(i,.4,(60 if i%2==0 else 55)) for i in range(10)]],70,bp,75);pon(mus,fg[:int(4.5*SR)],7.2,.26)
# D: bailecito que se corta de golpe con los faros (13,12 s)
bp=176;dz=midi([(a*1,.45,n+12) for a,_,n in EST[:9]],11,bp,100)+0;cor=int((13.12-12.28)*SR);pon(mus,dz[:cor],12.28,.42)
cz=midi([(i*.5,.3,(48,60,55,60)[i%4]) for i in range(16)],45,bp,95);pon(mus,cz[:cor],12.28,.34)
# F: estribillo a toda orquesta
bp=208;for_=None
for prog,oct_,g in((61,0,.40),(48,12,.32),(73,24,.16),(58,-12,.22)):
    pon(mus,midi([(a,d*.92,n+oct_) for a,d,n in EST],prog,bp,105)[:int(5.2*SR)],20.95,g)
pon(mus,midi([(i,.4,(36,43)[i%2]) for i in range(17)],32,bp,110)[:int(5.0*SR)],20.95,.34)
# cascabeles
def cascabel(d=.12):
    t=T(d);return sum(np.sin(2*np.pi*f*t+rng.random()*6)*rng.random() for f in(5200,6100,6900,7700,8600,9800))*env(t,.002,.035)*.12+filtro(ruido(d),5000,15000)*env(t,.001,.02)*.08
for i in range(33):pon(mus,cascabel(),20.95+i*30/bp,.8 if i%2==0 else .45)
# G: celesta inquietante del muñeco
pon(mus,midi([(0,.5,76),(1,.5,75),(2,2.5,70)],8,170,95),25.72,.42)
i0=int(25.72*SR);mus[i0-int(.5*SR):i0]*=np.linspace(1,.0,int(.5*SR))[:,None]
# ---- efectos
fx=pista()
vi=filtro(ruido(DUR+1),120,650);vi/=np.abs(vi).max();vi*=.6+.4*np.sin(np.arange(len(vi))/SR*.9);pon(fx,vi,0,.085);pon(fx,filtro(ruido(DUR),2500,9000)/4,0,.012)
def olfa(d=.13):t=T(d);return filtro(ruido(d),700,3800)*np.sin(np.pi*t/d)**1.5
for t_ in(.04,.22,.42,.62,.86):pon(fx,olfa(),t_,.42)
def bip(f,d=.09):t=T(d);return np.sin(2*np.pi*f*t)*np.minimum(1,np.minimum(t/.004,(d-t)/.01))
pon(fx,bip(1480),.0,.13);pon(fx,bip(1480),.14,.10)
def golpe(f=70,d=.4,r=.25):t=T(d);return np.sin(2*np.pi*(f*t+30*(1-np.exp(-t*18))/18))*env(t,.002,d/4)+filtro(ruido(d),200,2500)*env(t,.001,.03)*r
def nievep():d=.17;t=T(d);return filtro(ruido(d),900,5200)*env(t,.012,.05)*(1+.8*np.sign(np.sin(t*420)))
for k in range(5):pon(fx,nievep(),7.18+k*.285,.42,-.3+.1*k)
for k in range(5):pon(fx,nievep(),10.6+k*.24,.42,.2)
def clic(f=1900):t=T(.06);return np.sin(2*np.pi*f*t)*env(t,.0005,.008)+filtro(ruido(.06),1500,8000)*env(t,.0004,.006)
pon(fx,bip(300,.05),3.35,.16);pon(fx,bip(300,.05),3.5,.16);pon(fx,bip(220,.16),3.65,.18)   # batería baja
pon(fx,clic(),9.42,.6);pon(fx,golpe(150,.2,.6),9.44,.45)                 # desenchufa
for i,f in enumerate((784,622)):t=T(.3);pon(fx,np.sin(2*np.pi*f*t)*env(t,.005,.12),9.62+i*.15,.16)
pon(fx,clic(1500),12.18,.7);pon(fx,golpe(170,.2,.6),12.2,.5)
for i,f in enumerate((523,659,784,1047)):t=T(.4);pon(fx,(np.sin(2*np.pi*f*t)+.3*np.sin(4*np.pi*f*t))*env(t,.004,.14),12.26+i*.075,.17)
t=T(.42);pon(fx,(np.sign(np.sin(2*np.pi*415*t))+np.sign(np.sin(2*np.pi*523*t)))*np.minimum(1,np.minimum(t/.01,(.42-t)/.03)),13.12,.085);pon(fx,golpe(60,.5,.5),13.12,.7)
d=.28;t=T(d);pon(fx,filtro(ruido(d),600,6000)*np.sin(np.pi*t/d)*np.sin(2*np.pi*(900*t-1200*t*t)),13.14,.35)   # rayado de disco
for k in range(3):pon(fx,nievep(),16.32+k*.13,.30)
pon(fx,golpe(48,.9,.1),16.62,.8)
for k in(16.95,17.45):pon(fx,clic(950),k,.10)
pon(fx,golpe(52,1.0,.25),20.25,.85)                                         # «carbón»
def whoosh(d,a,b):
    t=T(d);x=ruido(d);y=np.zeros_like(x);M=12
    for i in range(M):f=a*(b/a)**(i/(M-1));c=(i+.5)/M*d;y+=filtro(x,f*.7,f*1.5)*np.exp(-((t-c)/(d/M*1.1))**2)
    return y/np.abs(y).max()*np.sin(np.pi*t/d)**.6
pon(fx,whoosh(1.5,250,2600),21.3,.42)
t=T(.9);te=np.sin(2*np.pi*(95*t+140*t*t+6*np.sin(2*np.pi*13*t)/13))*np.linspace(.1,1,len(t))**2;pon(fx,te,21.75,.20)     # cable tensándose
pon(fx,golpe(85,.7,1.6),22.62,1.1);pon(fx,filtro(ruido(.6),300,5000)*env(T(.6),.001,.12),22.62,.75)
for k in range(9):pon(fx,clic(rng.uniform(1200,4200)),22.66+rng.random()*.6,rng.uniform(.15,.4),rng.uniform(-.7,.7))
pon(fx,whoosh(.7,500,3500),22.85,.5)
for k in(.62,.70,.80,.93,1.1):pon(fx,golpe(120,.12,.9),22.62+k,.22)
pon(fx,golpe(64,.5,.8),25.75,.7);pon(fx,nievep(),25.72,.5)
# ---- voz: trozos de la toma
def lee(f):
    r=subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout;return np.frombuffer(r,np.float32).astype(float)
v=lee(RAIZ+'voz/Algenib.wav');v/=np.abs(v).max();voz=pista()
#        inicio, fin, momento, ganancia, pan, lejos
TROZOS=[(0,2.92,.22,.70,-.35,1),(3.70,8.20,3.12,1.0,0,0),(8.72,12.50,7.95,.95,.1,0),(13.55,14.05,13.62,1.0,-.1,0),(14.50,16.50,14.25,1.0,-.1,0),(17.15,19.4,17.82,1.12,0,0),(19.58,20.35,20.22,1.25,0,0),(20.95,23.30,20.98,1.0,.1,0),(23.75,26.0,23.45,.95,.35,1)]
for a,b,t0,g,pan,lej in TROZOS:
    s=v[int(a*SR):int(b*SR)].copy();n=int(.02*SR);s[:n]*=np.linspace(0,1,n);s[-n:]*=np.linspace(1,0,n)
    s=filtro(s,110,9500)
    if lej:
        s=filtro(s,220,5200)
        for d_,k in((.045,.30),(.09,.20),(.15,.12)):z=np.zeros(len(s)+int(.15*SR));z[:len(s)]=s;z[int(d_*SR):int(d_*SR)+len(s)]+=s*k;s=z[:len(s)]
    pon(voz,s,t0,g,pan)
# la música baja cuando habla
e=np.abs(voz).max(1);w=int(.12*SR);e=np.convolve(e,np.ones(w)/w,'same');duck=1/(1+9*e)
mix=voz*1.0+mus*duck[:,None]*.95+fx*.9
mix=mix[:N];mix[-int(.06*SR):]*=np.linspace(1,0,int(.06*SR))[:,None];mix=np.tanh(mix*1.15)*.9
with wave.open(RAIZ+'out/audio_crudo.wav','wb') as f:f.setnchannels(2);f.setsampwidth(2);f.setframerate(SR);f.writeframes((np.clip(mix,-1,1)*32767).astype(np.int16).tobytes())
subprocess.run(['ffmpeg','-y','-v','error','-i',RAIZ+'out/audio_crudo.wav','-af','loudnorm=I=-14:TP=-1.2:LRA=9','-ar','48000',RAIZ+'out/audio.wav'],check=True)
