"""Anima y renderiza. Uso: anim.py <salida> <escala%> <muestras> <hilos> f1,f2,... | anim.py ... a:b:paso:resto/n"""
import bpy,sys,math,json,os,numpy as np
from mathutils import Vector,Matrix,Euler
import os;W=os.environ.get('CENT_W','/home/user/w/');FPS=30
bpy.ops.wm.open_mainfile(filepath=W+'bl/escena.blend');S=bpy.context.scene;D=bpy.data
def trae(f):
    with D.libraries.load(W+f'bl/{f}.blend') as (a,b):b.objects=a.objects
    for o in b.objects:S.collection.objects.link(o)
    return {o.name:o for o in b.objects}
trae('santa');trae('reno')
SR=D.objects['SantaRig'];R1=D.objects['RenoRig'];TR=D.objects['Trineo']
def clona(nom,nariz):
    r=R1.copy();r.name=nom;S.collection.objects.link(r)
    for o in list(R1.children):
        if o.name=='D_nariz' and not nariz:continue
        c=o.copy();S.collection.objects.link(c);c.parent=r;c.name=nom+o.name
        for m in c.modifiers:
            if m.type=='ARMATURE':m.object=r
    return r
R2=clona('Reno2',False);R3=clona('Reno3',False)
grupo=lambda r:[r]+list(r.children)
def ver(l,v):
    for o in l:o.hide_render=not v
# ---- utilidades de pose: giros en ejes del cuerpo (X = inclinar adelante/atrás, Y = ladear, Z = girar)
def rot(rig,b,x=0,y=0,z=0,loc=None):
    pb=rig.pose.bones[b];M=pb.bone.matrix_local.to_3x3();Q=Euler([math.radians(v) for v in(x,y,z)],'XYZ').to_matrix()
    pb.rotation_mode='QUATERNION';pb.rotation_quaternion=(M.inverted()@Q@M).to_quaternion()
    pb.location=M.inverted()@Vector(loc) if loc else (0,0,0)
def cero(rig):
    for b in rig.pose.bones:b.rotation_mode='QUATERNION';b.rotation_quaternion=(1,0,0,0);b.location=(0,0,0)
IK={}
for s in'LR':
    e=D.objects.new('ik'+s,None);S.collection.objects.link(e);c=SR.pose.bones['lo'+s].constraints.new('IK');c.target=e;c.chain_count=2
    q=D.objects.new('po'+s,None);S.collection.objects.link(q);c.pole_target=q;c.pole_angle=math.radians(-90);IK[s]=(e,c,q)
def mano(s,p,k=1.):
    """p en coordenadas del mundo; None = brazo suelto"""
    e,c,q=IK[s]
    c.influence=k if p is not None else 0
    if p is not None:
        e.location=p;hom=SR.matrix_world@SR.pose.bones['up'+s].bone.head_local;x=-1 if s=='L' else 1
        q.location=SR.matrix_world@Vector((x*.75,.55,.75))
def pon(o,p,giro=0,incl=0,lad=0):o.location=p;o.rotation_euler=(math.radians(incl),math.radians(lad),math.radians(giro))
def suave(t,a,b):
    k=min(1,max(0,(t-a)/(b-a)));return k*k*(3-2*k)
def mez(a,b,k):return a+(b-a)*k
def salto(t,a,d=.25):  # llega y rebota
    k=(t-a)/d
    return 0 if k<=0 else 1-math.exp(-4.5*k)*math.cos(5*k)
def paso(rig,f,amp=26,rod=38):
    for s,p in(('L',0),('R',math.pi)):
        a=math.sin(f+p);rot(rig,'th'+s,x=-amp*a-6);rot(rig,'sh'+s,x=rod*max(0,math.cos(f+p))+8);rot(rig,'ft'+s,x=-6)
# ---- cable
cu=D.curves.new('cable','CURVE');cu.dimensions='3D';cu.bevel_depth=.017;cu.bevel_resolution=2;NC=40;sp=cu.splines.new('POLY');sp.points.add(NC-1);CO=D.objects.new('cable',cu);S.collection.objects.link(CO)
def material(n,col,em=0,ro=.4):
    m=D.materials.new(n);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*col,1);b.inputs['Roughness'].default_value=ro;b.inputs['Emission Color'].default_value=(*col,1);b.inputs['Emission Strength'].default_value=em;return m
MC=material('cablem',(.03,.55,.95),.35);cu.materials.append(MC)
def cable(A,B,largo,suelo=.03,ruido=0,t=0):
    A,B=Vector(A),Vector(B);d=(B-A).length;h=math.sqrt(max(0,largo*largo-d*d))*.42
    for i in range(NC):
        k=i/(NC-1);p=A.lerp(B,k);p.z-=h*4*k*(1-k);p.x+=ruido*math.sin(k*9+t*14)*k*(1-k);p.z+=ruido*math.cos(k*11+t*17)*k*(1-k)
        if p.z<suelo and suelo>0:p.x+=.12*math.sin(k*13);p.z=suelo
        sp.points[i].co=(*p,1)
# ---- conector
def caja(n,s,m,par=None,loc=(0,0,0)):
    bpy.ops.mesh.primitive_cube_add(size=1,location=(0,0,0));o=bpy.context.object;o.name=n;o.scale=s;bpy.ops.object.transform_apply(scale=True);b=o.modifiers.new('b','BEVEL');b.width=min(s)*.3;b.segments=3;o.data.materials.append(m)
    if par:o.parent=par
    o.location=loc;return o
CN=D.objects.new('conector',None);S.collection.objects.link(CN)
neg=material('neg',(.025,.025,.03));caja('cn1',(.17,.055,.06),neg,CN,(-.085,0,0));caja('cn2',(.05,.05,.13),neg,CN,(-.16,0,-.05));MV=material('cnled',(.05,1,.25),8);caja('cn3',(.05,.058,.02),MV,CN,(-.08,0,.03))
PUERTO=Vector((-.865,-1.80,.87));MP=material('puerto',(.05,1,.25),12)
bpy.ops.mesh.primitive_torus_add(major_radius=.055,minor_radius=.008,location=PUERTO,rotation=(0,math.radians(82),0));bpy.context.object.data.materials.append(MP)
WB=[D.objects['wallbox'],D.objects['wbled']];WB0=[o.location.copy() for o in WB];WP=Vector((-4.25,-1.75,1.06))
# ---- nieve
rng=np.random.default_rng(3);NF=1500;fp=rng.random((NF,3));fr=rng.uniform(.006,.0125,NF);fv=rng.uniform(.55,1.05,NF);g_=1.618;oc=np.array([(-1,g_,0),(1,g_,0),(-1,-g_,0),(1,-g_,0),(0,-1,g_),(0,1,g_),(0,-1,-g_),(0,1,-g_),(g_,0,-1),(g_,0,1),(-g_,0,-1),(-g_,0,1)])/1.9
fa=np.array([(0,11,5),(0,5,1),(0,1,7),(0,7,10),(0,10,11),(1,5,9),(5,11,4),(11,10,2),(10,7,6),(7,1,8),(3,9,4),(3,4,2),(3,2,6),(3,6,8),(3,8,9),(4,9,5),(2,4,11),(6,2,10),(8,6,7),(9,8,1)]);me=D.meshes.new('copos');me.from_pydata([(0,0,0)]*(NF*12),[],(fa[None]+np.arange(NF)[:,None,None]*12).reshape(-1,3).tolist());me.shade_smooth();me.materials.append(material('copo',(.9,.94,1),.25));FO=D.objects.new('copos',me);S.collection.objects.link(FO)
def nieva(t,x0,x1,y0,y1,cam):
    p=fp.copy();p[:,2]=(p[:,2]*6-t*fv)%6;p[:,0]=x0+(x1-x0)*p[:,0]+.12*np.sin(t*1.3+fp[:,1]*30);p[:,1]=y0+(y1-y0)*p[:,1]+.1*np.cos(t*1.1+fp[:,0]*30)
    d=np.linalg.norm(p-np.array(cam),axis=1);r=np.where(d<1.5,0,fr)*np.minimum(1,d/3+.25);v=(p[:,None]+oc[None]*r[:,None,None]).reshape(-1);me.vertices.foreach_set('co',v.astype(np.float32));me.update()
# ---- cámaras
cam=D.objects.new('cam',D.cameras.new('cam'));S.collection.objects.link(cam);S.camera=cam;cam.data.sensor_fit='VERTICAL';cam.data.clip_start=.02
def camara(p,a,fov,rol=0):
    cam.location=p;cam.rotation_euler=((Vector(a)-Vector(p)).to_track_quat('-Z','Y')@Euler((0,0,math.radians(rol))).to_quaternion()).to_euler();cam.data.angle=math.radians(fov)
NZ=D.materials['nariz'].node_tree.nodes['Principled BSDF'];TL=D.materials['trineoled'].node_tree.nodes['Principled BSDF'];
VE=D.materials['verde'].node_tree.nodes['Principled BSDF']
def faros(k):
    for s in(-1,1):D.objects[f'Lfaro{s}'].data.energy=260*k
def trineo_verde(k):
    c=(mez(1,.05,k),mez(.05,1,k),mez(.02,.2,k),1);TL.inputs['Emission Color'].default_value=c;TL.inputs['Base Color'].default_value=c
def puerto(k):
    for m in(MP,):m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=12*k
def quieto(r,t,f=0):
    rot(r,'neck',x=4*math.sin(t*1.1+f),z=9*math.sin(t*.7+f));rot(r,'head',x=5*math.sin(t*1.7+f),z=8*math.sin(t*.9+f+1))
def galope(r,t,f=0):
    for n,ph in(('fuL',0),('fuR',.6),('buL',2.6),('buR',3.2)):
        a=math.sin(t*15+f+ph);rot(r,n,x=-10-34*a);rot(r,n[0]+'l'+n[2],x=(38 if n[0]=='f' else -30)*max(0,math.cos(t*15+f+ph)))
    rot(r,'neck',x=10+5*math.sin(t*15+f));rot(r,'head',x=-6)
TRP=Vector((-.55,6.0,0))
def tiro(k=1,sube=(0,0,0),t=0,gal=False,rodolfo=True):
    """trineo en su sitio y renos enganchados"""
    s=Vector(sube);pi=0
    pon(TR,TRP+s,0,0,-min(24,s.length*9) if gal else 0)
    for r,(dx,dy),f in((R1,(2.55,-.38),0),(R2,(2.60,.42),1.7),(R3,(4.25,-.35),3.1)):
        an=math.radians(min(24,s.length*9)) if gal else 0
        p=TRP+s+Vector((dx*math.cos(an),dy,dx*math.sin(an)+(.08*math.sin(t*15+f) if gal else 0)));pon(r,p,90,0,-math.degrees(an)*0)
        r.rotation_euler=Euler((0,-an,0)).to_matrix().to_4x4().to_euler();r.rotation_euler=(Euler((0,-an,0)).to_matrix()@Euler((0,0,math.radians(90))).to_matrix()).to_euler()
        galope(r,t,f) if gal else quieto(r,t,f)
    ver(grupo(R1),rodolfo)
PLUG=TRP+Vector((-.45,-.70,.62))
# ---- planos: (inicio, fin, nombre)
PL=[('A',0,3.0),('B',3.0,7.1),('C',7.1,11.7),('D',11.7,16.3),('E',16.3,20.9),('F',20.9,25.2),('G',25.2,27.2)]
FRONT=((0,1.0,1.28),(-.35,6.2,1.32),60)
MN=D.objects['Muneco'];MCB=D.objects['MunecoCabeza'];MNL=[MN]+[o for o in MN.children_recursive]
def muneco(p,giro,cab=0):MN.location=p;MN.rotation_euler=(0,0,math.radians(giro));MCB.rotation_euler=(0,0,math.radians(cab))
lc=D.lights.new('Lcam','AREA');lc.color=(.8,.88,1);lc.size=.5;LC=D.objects.new('Lcam',lc);S.collection.objects.link(LC);LC.location=(0,.55,1.6);LC.rotation_euler=(math.radians(80),0,0)
ln=D.lights.new('Lnariz','POINT');ln.color=(1,.03,.02);ln.shadow_soft_size=.03;LN=D.objects.new('Lnariz',ln);S.collection.objects.link(LN)
COCHE=[D.objects[n] for n in('C_coche','C_cristal')]
def aplica(T):
    pl,a,b=next((p for p in PL if p[1]<=T<p[2]),PL[-1]);t=T-a
    cero(SR);cero(R1);cero(R2);cero(R3);ver(grupo(SR),True);ver(COCHE,True);ver(grupo(R2)+grupo(R3),True);puerto(1);trineo_verde(0);faros(0)
    for o,p in zip(WB,WB0):o.location=p;o.rotation_euler=(0,0,0)
    mano('L',None);mano('R',None);NZ.inputs['Emission Strength'].default_value=.42+.18*math.sin(T*5);muneco((-3.05,-4.0,0),20);ver([D.objects['C_cristal']],pl=='C')
    lug=(-4,4,.9,12);pon(CN,PUERTO+Vector((-.02,0,0)),0);cable(WP,PUERTO+Vector((-.2,0,-.12)),4.6)
    rot(SR,'chest',x=1.2*math.sin(T*2.2))
    if pl=='A':   # el reno olisquea la cámara
        camara((0,.62,1.36),(0,6.2,1.30),80,.5*math.sin(T*9)*math.exp(-3*t));ver(COCHE,False);tiro(t=T);ver(grupo(R3),False)
        ol=math.sin(t*13)*(1-suave(t,1.0,1.3));ac=suave(t,.95,1.35)
        y=mez(1.84,2.10,ac)+.02*ol-.05*math.exp(-t*7);pon(R1,(mez(-.05,.10,suave(t,.3,.9))+.02*math.sin(t*4),y,mez(-.09,-.12,ac)+.012*ol),mez(-3,5,ac))
        gi=suave(t,1.75,2.1);rot(R1,'neck',x=-4+3*ol+10*ac*(1-gi),z=-26*gi);rot(R1,'head',x=8+7*ol-10*ac,y=13*ac*(1-gi),z=-52*gi+10*math.sin(t*3)*(1-ac))
        pon(SR,(-1.75,5.1,0),25);rot(SR,'head',z=-14);mano('L',None);mano('R',(-1.25,4.6,mez(1.1,1.62,suave(t,.5,.8))+.08*math.sin(t*16)*suave(t,.7,.9)))
    elif pl=='B':  # el trineo, al 3 %
        camara(*FRONT);tiro(t=T);pon(SR,(-1.05,4.95,0),mez(165,20,suave(t,1.5,2.0)))
        rot(SR,'spine',x=mez(16,3,suave(t,1.3,1.8)));k=suave(t,1.9,2.3)
        rot(SR,'head',x=mez(16,4,k),z=mez(0,-24,k)+ (14*math.sin((t-2.3)*5)*suave(t,2.3,2.5)*(1-suave(t,3.2,3.5))),y=5*math.sin(t*3))
        if t<1.55:mano('L',PLUG+Vector((.25,-.22,.12+.05*math.sin(t*20))));mano('R',(-.62,5.0,1.0))
        else:
            q=suave(t,1.9,2.25);mano('R',Vector((-.45,4.6,mez(1.0,1.32,q)+.03*math.sin(t*9))));mano('L',Vector((-1.62,4.62,mez(1.0,1.32,q)+.03*math.sin(t*9+1))))
        pon(SR,SR.location,SR.rotation_euler.z*57.2958)
    elif pl=='C':  # roba el cable
        lug=(-4,-.9,-5,.6);camara((-1.22,.95,1.20),(-1.86,-2.4,.93),60);av=62*suave(t,.5,1.0)*(1-suave(t,1.36,1.42))+66*suave(t,2.35,2.6);muneco((-3.05,-4.0,0),20,av+0);tiro(t=T);an=suave(t,0,1.25)
        x=mez(-3.0,-1.72,an);y=mez(-2.9,-1.98,an);sale=suave(t,3.45,4.6);x=mez(x,-2.35,sale);y=mez(y,.1,sale)
        fase=t*11 if t<1.25 or t>3.45 else 0;bo=.05*abs(math.sin(fase)) if fase else 0
        g=mez(mez(125,88,suave(t,1.0,1.3)),178,suave(t,3.2,3.6));pon(SR,(x,y,bo),g)
        if fase:paso(SR,fase,24,46)
        mira=suave(t,1.35,1.5)*(1-suave(t,2.05,2.2));rot(SR,'spine',x=mez(9,17,mira));rot(SR,'head',x=mez(4,-10,mira),z=mira*(62*math.sin((t-1.35)*7.2)))
        saca=suave(t,2.3,2.62)
        if t<1.25:mano('L',SR.matrix_world@Vector((-.33,-.42,1.12)));mano('R',SR.matrix_world@Vector((.33,-.42,1.12+.05*math.sin(t*11))))
        else:
            if t<2.62:
                P=PUERTO+Vector((-.02-.34*saca-.02*math.sin(t*40)*suave(t,2.05,2.2)*(1-saca),0,.05*saca));giro=0
            else:P=SR.matrix_world@Vector((.22,-.42,1.06+.03*math.sin(t*9)));giro=math.degrees(SR.rotation_euler.z)-90+20
            pon(CN,P,giro);agarre=P+Vector((-.15,0,.02)) if t<2.62 else P
            kk=suave(t,1.25,1.6);base=SR.matrix_world@Vector((.33,-.42,1.12));mano('R',base.lerp(agarre,kk));mano('L',SR.matrix_world@Vector((-.33,-.40,1.12)))
            if t>2.62:mano('L',SR.matrix_world@Vector((-.34,-.42,1.13+.04*math.sin(t*11))))
        puerto(1-suave(t,2.35,2.45));cable(WP,CN.matrix_world@Vector((-.16,0,-.1)) if False else CN.location+Vector((-.14,0,-.10)),4.6)
    elif pl=='D':  # lo enchufa al trineo y lo pillan
        kf=1 if t>1.42 and not(1.50<t<1.58) else 0;faros(kf)
        zz=suave(t,1.62,1.80);camara(FRONT[0],(mez(-.35,-1.45,zz),6.2,mez(1.32,1.22,zz)),mez(60,33,zz));tiro(t=T);en=suave(t,.15,.5);pon(CN,PLUG+Vector((0,mez(-.40,-.02,en),0)),90);trineo_verde(1 if t>.5 else 0);cable(WP,PLUG+Vector((0,mez(-.55,-.18,en),-.1)),9.5);puerto(0)
        g=suave(t,2.0,2.75);pon(SR,(-1.55,4.85,0),mez(128,28,suave(t,2.15,2.8)));fe=0 if t<.6 or t>1.42 else math.sin((t-.6)*13)
        rot(SR,'spine',x=14*(1-suave(t,.5,.8)),y=7*fe);rot(SR,'hips',y=-6*fe,loc=(.03*fe,0,-.03*abs(fe)));rot(SR,'head',x=2,z=mez(0,-66,suave(t,1.75,2.15))*(1-suave(t,2.3,2.8))-6*suave(t,2.3,2.8),y=-6*fe)
        if t<.62:mano('R',CN.location+Vector((0,-.12,0)));mano('L',SR.matrix_world@Vector((-.3,-.4,1.0)))
        else:
            q=suave(t,.62,.85)
            mano('R',(CN.location+Vector((0,-.12,0))).lerp(SR.matrix_world@Vector((.42,-.36,1.36+.09*fe)),q));mano('L',(SR.matrix_world@Vector((-.3,-.4,1.0))).lerp(SR.matrix_world@Vector((-.42,-.36,1.36-.09*fe)),q))
        for n in('browL','browR'):rot(SR,n,loc=(0,0,.012*suave(t,1.45,1.55)))
    elif pl=='E':  # se asoma a la cámara
        faros(1);ver(COCHE,False);trineo_verde(1);tiro(t=T);puerto(0);cable(WP,PLUG+Vector((0,-.18,-.1)),9.5);pon(CN,PLUG,90)
        camara((0,.62,1.36),(0,6.2,1.36),70);en=salto(t,.05,.42);ac=suave(t,3.0,3.3)
        pon(SR,(mez(-.75,.03,en),mez(1.62,1.36,suave(t,1.9,3.2)),mez(-.52,-.27,en)-.30*suave(t,4.2,4.5)));SR.rotation_euler=(0,0,math.radians(mez(-34,0,en)))
        rot(SR,'spine',x=6);rot(SR,'neck',x=6,y=mez(-10,0,en));hab=1 if 1.55<t<3.15 or 3.95<t<4.35 else 0
        rot(SR,'head',x=-9+1.5*math.sin(t*2)+5*ac+hab*2*math.sin(t*19),y=mez(12,0,en)+9*suave(t,.75,1.0)*(1-suave(t,1.35,1.55)),z=3*math.sin(t*1.3))
        ey=22*math.sin((t-.7)*5.5)*suave(t,.7,.8)*(1-suave(t,1.35,1.45))
        for n in('eyeL','eyeR'):rot(SR,n,z=ey,x=-3)
        ce=suave(t,1.4,1.6);so=suave(t,.3,.45)*(1-ce)
        rot(SR,'browL',y=-16*ce,loc=(.006*ce,0,.013*so-.008*ce));rot(SR,'browR',y=16*ce,loc=(-.006*ce,0,.013*so-.008*ce));rot(SR,'mos',x=hab*7*math.sin(t*23),loc=(0,0,hab*.004*math.sin(t*23)))
        lug=(-4,4,1.6,12)
    elif pl in'FG':  # despega con el cargador puesto
        u=t if pl=='F' else 4.3+t;faros(1);trineo_verde(1);puerto(0);camara(FRONT[0],(mez(-.35,.25,suave(u,.6,1.4)),6.2,mez(1.32,2.3,suave(u,.9,1.9))),mez(60,78,suave(u,.5,1.4)),.9*math.sin(u*31)*math.exp(-3*abs(u-1.75))*(u>1.7))
        v=max(0,u-.55);s=Vector((.55*v**1.75,-.12*v,.42*v**2.1)) if v<9 else Vector();tiro(sube=s,t=u,gal=u>.45);an=math.radians(min(24,s.length*9))
        base=TR.matrix_world if False else Matrix.Translation(TR.location)@TR.rotation_euler.to_matrix().to_4x4()
        pon(SR,(0,0,0));SR.matrix_world=base@Matrix.Translation((.22,-.05,.10))@Matrix.Rotation(math.radians(90),4,'Z')
        for q in'LR':rot(SR,'th'+q,x=-78);rot(SR,'sh'+q,x=70)
        mano('R',base@Vector((.62,-.2,1.05+.12*math.sin(u*14))));mano('L',base@Vector((.2,.6,mez(1.2,2.0,suave(u,1.9,2.3))+.1*math.sin(u*10)))) 
        rot(SR,'head',z=-35*suave(u,1.9,2.4),x=-6);rot(SR,'spine',x=-4)
        en=base@Vector((-.45,-.70,.62));pon(CN,en,90);CN.rotation_euler.y=-an
        Lm=9.0;sal=u>1.72
        if not sal:cable(WP,en+Vector((0,-.16,-.08)),max((en-WP).length+.02,mez(9.5,(en-WP).length+.05,suave(u,.6,1.7))))
        else:
            # la caja sale volando detrás del cable
            w=u-1.72;k=1-math.exp(-1.9*w);col=en+Vector((-1.3,-1.1,-2.2-.3*math.sin(w*5)))
            p=WP.lerp(col,k)+Vector((0,0,1.0*math.sin(min(1,w/.8)*math.pi)))
            for o,p0 in zip(WB,WB0):o.location=p+(p0-WB0[0]);o.rotation_euler=(w*7,w*5,w*3)
            WB[1].hide_render=True;cable(p,en+Vector((0,-.16,-.08)),(p-en).length*1.06,0,.5,w)
        if pl=='G':
            en_=salto(t,.55,.35);muneco((mez(-1.3,-.12,en_),3.35,-.02),mez(-30,0,en_),0);MN.rotation_euler.y=math.radians(9*math.sin((t-.55)*9)*math.exp(-3*max(0,t-.55))*(t>.55));faros(1)
            if t<.5:muneco((-9,3,0),0)
    bpy.context.view_layer.update();LN.location=R1.matrix_world@R1.pose.bones['head'].tail+Vector((0,-.13,.03));ln.energy=.9 if pl=='A' else 2;lc.energy=2.6 if pl=='E' else 0
    WB[1].hide_render=(pl in'FG' and T-20.9>1.72)
    nieva(T,*lug,cam.location);return pl
def cajas():
    from bpy_extras.object_utils import world_to_camera_view as w2c
    bpy.context.view_layer.update();r={}
    def bb(ps,m=(.0,.0)):
        q=[w2c(S,cam,p) for p in ps];q=[(p.x,1-p.y) for p in q if p.z>.05]
        if not q:return None
        xs,ys=zip(*q);return [round(float(v),4) for v in(min(xs)-m[0],min(ys)-m[1],max(xs)+m[0],max(ys)+m[1])]
    if not SR.children[0].hide_render:r['santa']=bb([SR.matrix_world@b.tail for b in SR.pose.bones]+[SR.matrix_world@b.head for b in SR.pose.bones],(.02,.015))
    if not R1.children[0].hide_render:r['reno']=bb([R1.matrix_world@(b.tail) for b in R1.pose.bones]+[R1.matrix_world@(R1.pose.bones['head'].matrix@Vector((0,0,.0)))],(.02,.03))
    r['trineo']=bb([TR.matrix_world@Vector((x,y,z)) for x in(-1.6,1.5) for y in(-.7,.7) for z in(0,1.6)]);r['caja']=bb([WB[0].matrix_world.translation],(.05,.03));return r
def motor(esc,mu,hil):
    r=S.render;r.engine='CYCLES';c=S.cycles;c.samples=mu;c.use_adaptive_sampling=True;c.adaptive_threshold=.05;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.denoising_prefilter='FAST';c.max_bounces=4;c.diffuse_bounces=2;c.glossy_bounces=2;c.transmission_bounces=3;c.caustics_reflective=c.caustics_refractive=False;c.sample_clamp_indirect=3;c.use_light_tree=True
    r.resolution_x=1080;r.resolution_y=1920;r.resolution_percentage=esc;r.threads_mode='FIXED';r.threads=hil;r.use_persistent_data=True;r.image_settings.file_format='JPEG';r.image_settings.quality=95
    S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=1.0
if __name__=='__main__':
    sal,esc,mu,hil,q=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),sys.argv[5];os.makedirs(sal,exist_ok=True);motor(esc,mu,hil)
    if ':' in q:
        a,b,p,m=q.split(':');k,n=map(int,m.split('/'));fs=[f for i,f in enumerate(range(int(a),int(b),int(p))) if i%n==k]
    else:fs=[int(x) for x in q.split(',')]
    import time
    for f in fs:
        ruta=f'{sal}/{f:04d}.jpg'
        if os.path.exists(ruta) and ':' in q:continue
        t0=time.time();aplica(f/FPS);aplica(f/FPS);bpy.context.view_layer.update();json.dump(cajas(),open(f'{sal}/{f:04d}.json','w'));S.frame_set(f);S.render.filepath=ruta;bpy.ops.render.render(write_still=True);print('INFO',f,round(time.time()-t0,1),flush=True)
