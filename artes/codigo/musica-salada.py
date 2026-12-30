"""Música original do vídeo de saladas. Uso: musica-salada.py PASTA_DO_VIOLAO SAIDA.wav (12 s, virada em 8,95 s)"""
import numpy as np, subprocess, glob, os, re, sys, wave
SR=48000; D=12; N=D*SR; B=8.95/16; rng=np.random.default_rng(7)
nm={'C':0,'Cs':1,'D':2,'Ds':3,'E':4,'F':5,'Fs':6,'G':7,'Gs':8,'A':9,'As':10,'B':11}; S={}
for p in glob.glob(sys.argv[1]+'/*.mp3'):
    m=re.match(r'([A-G]s?)(\d)',os.path.basename(p)); k=12*(int(m[2])+1)+nm[m[1]]
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
    a=a[max(0,np.argmax(np.abs(a)>.03*np.abs(a).max())-60):]
    w=a[int(.12*SR):int(.12*SR)+16384]
    if len(w)<16384: continue
    X=np.fft.irfft(np.abs(np.fft.rfft(w*np.hanning(16384),65536))**2); f0=440*2**((k-69)/12); lo,hi=int(SR/f0/1.12),int(SR/f0*1.12)+2; j=lo+np.argmax(X[lo:hi]); y0,y1,y2=X[j-1:j+2]
    c=1200*np.log2(SR/(j+.5*(y0-y2)/(y0-2*y1+y2))/f0)
    if abs(c)<25 and len(a)/SR>1.2: S[k]=(a,c)
out=np.zeros((N+3*SR,2))
def poe(x,t,pan=0,g=1.):
    i=int(max(0,t)*SR); n=min(len(x),len(out)-i); out[i:i+n,0]+=x[:n]*g*np.sqrt(.5-.5*pan); out[i:i+n,1]+=x[:n]*g*np.sqrt(.5+.5*pan)
def corda(t,k,v,d,pan=0):
    s=min(S,key=lambda q:abs(q-k)); a,c=S[s]; r=2**((k-s-c/100)/12); n=int(min(d,len(a)/SR/r-.02)*SR); x=np.interp(np.arange(n)*r,np.arange(len(a)),a); x/=np.sqrt((x[:int(.2*SR)]**2).mean())+1e-9
    q=min(n,int(.05*SR)); x[-q:]*=np.cos(np.linspace(0,np.pi/2,q))**2; poe(x,t+rng.normal(0,.003),pan,v*.1)
def marimba(t,k,v,pan=.15):
    f=440*2**((k-69)/12); x=np.arange(int(.7*SR))/SR; poe((np.sin(2*np.pi*f*x)*np.exp(-x*7)+.28*np.sin(2*np.pi*f*3.93*x)*np.exp(-x*22)+.08*np.sin(2*np.pi*f*9.2*x)*np.exp(-x*55))*np.minimum(1,x/.002),t,pan,v*.3)
def baixo(t,k,v,d):
    f=440*2**((k-69)/12); x=np.arange(int(d*SR))/SR; y=np.tanh(1.6*(np.sin(2*np.pi*f*x)+.35*np.sin(4*np.pi*f*x)*np.exp(-x*6)+.12*np.sin(6*np.pi*f*x)*np.exp(-x*10)))*np.exp(-x*2.2)*np.minimum(1,x/.004)*np.minimum(1,(d-x)/.03); poe(y,t,0,v*.3)
def ruido(d,lo,hi):
    n=int(d*SR); X=np.fft.rfft(rng.normal(0,1,n)); f=np.fft.rfftfreq(n,1/SR); X*=1/(1+(lo/np.maximum(f,1))**6)/(1+(f/hi)**6); y=np.fft.irfft(X,n); return y/np.abs(y).max()
def palma(t,v):
    for q,g in ((0,.6),(.011,.8),(.023,1)): x=ruido(.16,900,4200); poe(x*np.exp(-np.arange(len(x))/SR*(90 if g<1 else 30)),t+q,rng.uniform(-.3,.3),v*g*.3)
def choc(t,v): x=ruido(.07,6000,14000); a=np.arange(len(x))/SR; poe(x*np.minimum(1,a/.012)*np.exp(-a*55),t,-.35,v*.12)
def bumbo(t,v): x=np.arange(int(.25*SR))/SR; poe(np.sin(2*np.pi*(52*x+2.2*(1-np.exp(-x*35))))*np.exp(-x*16),t,0,v*.55)
AC=[((60,64,67,72),36),((57,60,64,69),33),((57,60,65,69),41),((59,62,67,71),43)]  # dó, lá menor, fá, sol
MEL=[[(0,76),(1.5,79),(2,76)],[(.5,72),(1.5,76),(3,74)],[(0,72),(1.5,77),(2,76),(3,72)],[(0,74),(1,79),(2,81),(2.5,83),(3,79)]]
sw=lambda b:int(b)+(b%1)*1.12 if b%1 else b
for c,(ac,bx) in enumerate(AC):
    b0=c*4
    for o,d in ((0,.8),(1.5,.3),(2,.7),(3.5,.3)): baixo((b0+sw(o))*B,bx+(7 if o==2 else 0),.8 if o==0 else .6,d*B*1.3)
    for o,v in ((.5,.5),(1,.75),(1.5,.45),(2.5,.5),(3,.75),(3.5,.45)):
        for i,k in enumerate(ac if o%1==0 else ac[::-1]): corda((b0+sw(o))*B+i*.011,k+12,v*(.8 if i else 1),.17,-.25+.1*i)
    for o,k in MEL[c]: marimba((b0+sw(o))*B,k+12,.8)
    if c>0 or True:
        for o in (0,2): bumbo((b0+o)*B,.8 if c else .5)
        for o in (1,3): palma((b0+o)*B,.7 if c else .45)
    for o in np.arange(0,4,.5): choc((b0+sw(o))*B,.9 if o%1 else .55)
T=8.95  # virada: entra a logo
for i,k in enumerate((60,64,67,72,76)): corda(T+i*.014,k,.95,1.1,-.3+.15*i)
baixo(T,36,.9,.9); bumbo(T,1); palma(T,.8)
for o,k in ((0,84),(.5,88),(1,91),(1.5,88),(2,91),(3,93),(3.5,95)): marimba(T+sw(o)*B,k,.8)
for o in (1,2,3):
    for i,k in enumerate((72,76,79) if o<3 else (71,74,79)): corda(T+o*B+i*.011,k,.6,.17,-.2+.15*i)
    choc(T+o*B,.7); (palma if o%2 else bumbo)(T+o*B,.7)
baixo(T+2*B,43,.6,.5)
F=T+4*B
for i,k in enumerate((60,64,67,72,79)): corda(F+i*.012,k,1,1.2,-.3+.15*i)
baixo(F,36,.9,.8); bumbo(F,1); palma(F,.8); marimba(F,96,.9)
m=out[:N]; ir=rng.normal(0,1,(int(.5*SR),2))*np.exp(-np.arange(int(.5*SR))/(.11*SR))[:,None]; L=N+len(ir); f=np.fft.rfftfreq(L,1/SR); IR=np.fft.rfft(ir,L,axis=0)*(1/(1+(f/4500)**2)*np.clip(f/250,0,1))[:,None]
w=np.fft.irfft(np.fft.rfft(m,L,axis=0)*IR,axis=0)[:N]; m=m/np.abs(m).max()+.12*w/np.abs(w).max(); m*=np.interp(np.arange(N)/SR,[0,11.5,11.98,12],[1,1,0,0])[:,None]; m=np.tanh(m*1.5/np.abs(m).max()); m*=.85/np.abs(m).max()
o=wave.open(sys.argv[2],'wb'); o.setnchannels(2); o.setsampwidth(2); o.setframerate(SR); o.writeframes((m*32767).astype('<i2').tobytes()); o.close()
print(len(S),'amostras;','rms por tempo:',[round(float(np.sqrt((m[int(i*B*SR):int((i+1)*B*SR)]**2).mean())),2) for i in range(21)])
