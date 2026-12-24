"""Rótulos, filtro de cámara y montaje. Uso: montar.py <carpeta de fotogramas> <salida.mp4> [f1,f2 para fotos sueltas]"""
import sys,os,json,math,subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from concurrent.futures import ProcessPoolExecutor
RAIZ=os.environ.get('CENT_W','/home/user/w/');FR=sys.argv[1];SAL=sys.argv[2];FPS=30;NF=816;A,H=1080,1920
MV=os.environ.get('MONTSERRAT',''+os.path.dirname(os.path.abspath(__file__))+'/../motor/fuentes/Montserrat-VF.ttf');MONO='/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf'
_c={}
def fu(t,peso=900):
    if (t,peso) not in _c:
        f=ImageFont.truetype(MV,t);f.set_variation_by_axes([peso]);_c[(t,peso)]=f
    return _c[(t,peso)]
def mo(t):
    return _c.setdefault(('m',t),ImageFont.truetype(MONO,t))
ROJO=(255,45,60);VERDE=(70,255,130);BL=(255,255,255)
SUB=[(.22,1.10,'Rodolfo…'),(1.18,3.0,'¡Deja el coche, hombre!'),(3.12,4.62,'Al tres por ciento…'),(5.08,6.3,'y me quedan'),(5.62,7.1,'¡cuatrocientas casas!'),
 (7.98,9.30,'Cinco minutitos…'),(9.45,11.6,'que aquí no se entera nadie'),(13.62,14.2,'Uy.'),(14.32,14.95,'¿Eso…'),(15.0,16.3,'…está grabando?'),
 (17.85,19.15,'Como subas esto'),(19.15,20.12,'a internet…'),(20.2,20.9,'CARBÓN.'),(21.0,23.3,'¡Tira, Rodolfo, tira!'),(23.45,24.5,'¡Jo, jo, jo!'),(24.5,25.2,'¡Feliz Navidad!')]
CAMS=[(0,'CÁMARA DELANTERA'),(7.1,'CÁMARA LATERAL IZQ.'),(11.7,'CÁMARA DELANTERA')]
CORTES=(3.0,7.1,11.7,16.3,20.9,25.2)
def sua(t,a,b):k=min(1,max(0,(t-a)/(b-a)));return k*k*(3-2*k)
def pop(t,a,d=.16):k=(t-a)/d;return 0 if k<=0 else (1 if k>=1 else 1+.35*math.sin(k*math.pi)*(1-k)-(1-k)**3)
yy,xx=np.mgrid[0:H,0:A].astype(np.float32);u=(xx-A/2)/(A/2);v=(yy-H/2)/(H/2);r2=u*u*.45+v*v*.55
VIN=(1-.42*np.clip(r2-.15,0,1)**1.3)[...,None].astype(np.float32);del xx,yy,u,v
GR=[np.random.default_rng(i).normal(0,1,(H//2,A//2,1)).astype(np.float32) for i in range(6)];GR=[np.repeat(np.repeat(g,2,0),2,1) for g in GR]
def texto(d,xy,s,f,fill=BL,borde=0,an='mm',col=(0,0,0)):d.text(xy,s,font=f,fill=fill,anchor=an,stroke_width=borde,stroke_fill=col)
def marco(d,b,col,et,al=255,gr=5):
    x0,y0,x1,y1=b;L=min(70,(x1-x0)*.28,(y1-y0)*.28)
    for (x,y,sx,sy) in((x0,y0,1,1),(x1,y0,-1,1),(x0,y1,1,-1),(x1,y1,-1,-1)):
        d.line([(x,y),(x+sx*L,y)],fill=(*col,al),width=gr);d.line([(x,y),(x,y+sy*L)],fill=(*col,al),width=gr)
    if et:
        f=mo(34);w=d.textlength(et,font=f)+28;ex=min(max(x0-3,30),A-w-30);ey=max(y0-52,318);d.rounded_rectangle((ex,ey,ex+w,ey+48),8,fill=(*col,al));d.text((ex+14,ey+24),et,font=f,fill=(10,10,12,al) if col!=ROJO else (255,255,255,al),anchor='lm')
def caja(j,k,mx=0):
    b=j.get(k)
    if not b:return None
    x0,y0,x1,y1=b[0]*A,b[1]*H,b[2]*A,b[3]*H
    if x1<40 or x0>A-40 or y1<200 or y0>H-60:return None
    return max(28,x0),max(372,y0),min(A-28,x1),min(H-40,y1)
def bateria(d,x,y,p,col):
    d.rounded_rectangle((x-12,y-12,x+290,y+92),18,fill=(8,10,14,205));d.rounded_rectangle((x,y,x+118,y+60+20),12,outline=(255,255,255,255),width=5);d.rounded_rectangle((x+120,y+24,x+130,y+56),4,fill=(255,255,255,255))
    d.rounded_rectangle((x+10,y+10,x+10+max(8,98*p/100),y+70),6,fill=(*col,255));d.text((x+146,y+40),f'{p} %',font=fu(56),fill=(*col,255),anchor='lm')
def cuadro(f):
    t=f/FPS;im=Image.open(f'{FR}/{f:04d}.jpg').convert('RGB');j=json.load(open(f'{FR}/{f:04d}.json'))
    im=im.resize((A,H),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2.2,70,2))
    a=np.asarray(im).astype(np.float32);a[1:]+=0
    # temblor de color de cámara barata, viñeta, grano; fallo breve en cada corte
    a[:,2:,0]=a[:,:-2,0].copy();a=a*VIN;lum=a.mean(2,keepdims=True);a=a+GR[f%6]*(5.5-3*lum/255)
    for c in CORTES:
        if 0<=t-c<.10:
            rn=np.random.default_rng(f)
            for _ in range(9):y=rn.integers(0,H-90);h=rn.integers(12,90);a[y:y+h]=np.roll(a[y:y+h],int(rn.integers(-90,90)),1)
            a*=1.15
    if 13.12<=t<13.32:a=a*(1+1.1*(1-(t-13.12)/.2))
    im=Image.fromarray(np.clip(a,0,255).astype(np.uint8));o=Image.new('RGBA',(A,H),(0,0,0,0));d=ImageDraw.Draw(o)
    al=13.12<=t<20.9;c=ROJO if al else BL
    # barra del sistema
    seg=7+int(t);d.rounded_rectangle((36,196,A-36,300),20,fill=(8,10,14,150))
    if int(t*2)%2==0 or al:d.ellipse((60,232,92,264),fill=(*ROJO,255))
    d.text((108,229),'MODO CENTINELA' if not al else 'PRESENCIA DETECTADA',font=fu(34,800),fill=(*c,255),anchor='lm');cn=[n for a_,n in CAMS if t>=a_][-1];d.text((108,270),cn,font=mo(24),fill=(215,220,230,255),anchor='lm')
    d.text((A-62,229),f'03:12:{seg:02d}',font=mo(36),fill=(255,255,255,255),anchor='rm');d.text((A-62,270),'24/12/2026',font=mo(24),fill=(215,220,230,255),anchor='rm')
    if al:
        g=int(150+80*math.sin(t*11));
        for i in range(7):d.rectangle((i,i,A-1-i,H-1-i),outline=(*ROJO,g))
    # detección
    s=caja(j,'santa');r=caja(j,'reno');tr=caja(j,'trineo')
    if t<3.0 and r and t>.55:marco(d,r,BL if t<1.35 else VERDE,'¿PERRO? 41 %' if t<1.35 else 'RENO 99 %')
    if 3.35<t<7.1:
        if s:marco(d,s,BL if t<4.6 else VERDE,'PERSONA 88 %' if t<4.6 else 'PAPÁ NOEL 99 %')
        if t>3.5 and int(t*4)%4!=0 or t>4.6:bateria(d,640,1220,3,ROJO)
    if 7.1<=t<11.7 and s and t>7.4:marco(d,s,VERDE if t<9.45 else ROJO,'PAPÁ NOEL 99 %' if t<9.45 else 'ROBANDO LUZ 100 %')
    if 12.25<t<13.12:bateria(d,640,1220,3+int((t-12.25)*11),VERDE)
    if 13.4<t<16.3 and s:marco(d,s,ROJO,'PILLADO 100 %')
    if 16.95<t<20.25 and s:
        k=j['santa'];w=(k[2]-k[0])*A;cx=(k[0]+k[2])/2*A;y0=k[1]*H-24  # la cabeza, no los hombros
        n='NERVIOSO 97 %' if t<17.75 else 'AMENAZANDO 100 %';marco(d,(cx-.23*w,y0,cx+.23*w,y0+.42*w),ROJO,n)
    if t>=22.75 and t<24.6:
        k=caja(j,'caja')
        if k and k[2]-k[0]>20:marco(d,k,ROJO,'TU CARGADOR')
    if t>=25.95:marco(d,(120,940,690,1890),VERDE if t<26.35 else ROJO,'MUÑECO DE NIEVE' if t<26.35 else '¿SE HA MOVIDO?')
    # gancho
    if t<3.0:
        e=1.0;y=400
        for tx,co,ti in(('ESTO GRABÓ UN TESLA',(255,255,255),66),('EN NOCHEBUENA',(255,214,40),92)):
            f_=fu(ti);w=d.textlength(tx,font=f_);d.rounded_rectangle((A/2-w/2-26,y-ti*.66,A/2+w/2+26,y+ti*.66),16,fill=(10,10,14,232));d.text((A/2,y),tx,font=f_,fill=(*co,255),anchor='mm');y+=ti*.66+82
    # subtítulos
    act=[x for x in SUB if x[0]<=t<x[1]]
    if act:
        a0,b0,tx=act[-1];big=tx=='CARBÓN.';k=pop(t,a0);ti=int((150 if big else 82)*max(.3,k));f_=fu(ti);pal=tx.split();lin=[]
        for p in pal:
            if lin and d.textlength(lin[-1]+' '+p,font=f_)<840:lin[-1]+=' '+p
            else:lin.append(p)
        y=1395-(len(lin)-1)*48
        if 16.3<=t<20.9:y=1420
        for l in lin:texto(d,(A/2-20,y),l,f_,(255,214,40) if not big else ROJO,int(ti*.13));y+=98
    # aviso del móvil
    if 24.15<t<25.95:
        k=sua(t,24.15,24.4)*(1-sua(t,25.75,25.95));y=int(-190+(330+190)*k);d.rounded_rectangle((60,y,A-60,y+178),40,fill=(242,243,247,240));d.rounded_rectangle((90,y+38,192,y+140),24,fill=(215,30,45,255));d.polygon([(148,y+52),(116,y+96),(139,y+96),(132,y+128),(166,y+82),(143,y+82)],fill=(255,255,255,255))
        d.text((220,y+42),'Tu coche',font=fu(34,800),fill=(20,20,25,255),anchor='lm');d.text((A-95,y+42),'ahora',font=fu(28,500),fill=(110,112,120,255),anchor='rm');d.text((220,y+88),'Carga interrumpida. Batería: 4 %',font=fu(33,600),fill=(30,30,36,255),anchor='lm');d.text((220,y+134),'Cargador: no se encuentra',font=fu(33,600),fill=(215,30,45,255),anchor='lm')
    if t>=25.95:
        for i,l in enumerate(('Mándaselo a quien siempre','te quita el cargador')):texto(d,(A/2,430+i*74),l,fu(60),BL if i==0 else (255,214,40),8)
    d.text((44,1868),'@chollesla',font=fu(34,800),fill=(255,255,255,170),anchor='lm',stroke_width=2,stroke_fill=(0,0,0,120))
    im.paste(o,(0,0),o);return im.tobytes()
if __name__=='__main__':
    if len(sys.argv)>3:
        for f in map(int,sys.argv[3].split(',')):Image.frombytes('RGB',(A,H),cuadro(f)).save(f'{SAL}_{f:04d}.jpg',quality=88)
        sys.exit()
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{A}x{H}','-r','30','-i','-','-i',RAIZ+'out/audio.wav','-map','0:v','-map','1:a','-c:v','libx264','-preset','medium','-crf','19','-maxrate','12M','-bufsize','20M','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',SAL],stdin=subprocess.PIPE)
    with ProcessPoolExecutor(4) as ex:
        for b in ex.map(cuadro,range(NF),chunksize=4):p.stdin.write(b)
    p.stdin.close();sys.exit(p.wait())
