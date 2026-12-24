"""Monta el escenario (casa, calle nevada, Tesla, trineo) y lo guarda en bl/escena.blend"""
import bpy,math,random,numpy as np
from mathutils import Vector,Matrix
import os;W=os.environ.get('CENT_W','/home/user/w/')
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;C=S.collection
def mat(n,col,ro=.6,em=None,es=0,me=0):
    m=bpy.data.materials.get(n) or bpy.data.materials.new(n);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*col,1);b.inputs['Roughness'].default_value=ro;b.inputs['Metallic'].default_value=me
    if em:b.inputs['Emission Color'].default_value=(*em,1);b.inputs['Emission Strength'].default_value=es
    return m
def texmat(n,base,sc,tint=1.,bump=1.):
    m=bpy.data.materials.new(n);m.use_nodes=True;nt=m.node_tree;b=nt.nodes['Principled BSDF'];tc=nt.nodes.new('ShaderNodeTexCoord');mp=nt.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(sc,sc,sc);nt.links.new(tc.outputs['Object'],mp.inputs[0])
    def im(s,cs):
        i=nt.nodes.new('ShaderNodeTexImage');i.image=bpy.data.images.load(W+f'tex/{base}_{s}.jpg');i.image.colorspace_settings.name=cs;i.projection='BOX';i.projection_blend=.2;nt.links.new(mp.outputs[0],i.inputs[0]);return i
    d=im('Diffuse','sRGB');h=nt.nodes.new('ShaderNodeHueSaturation');h.inputs['Value'].default_value=tint;nt.links.new(d.outputs[0],h.inputs['Color']);nt.links.new(h.outputs[0],b.inputs['Base Color'])
    nt.links.new(im('Rough','Non-Color').outputs[0],b.inputs['Roughness']);nm=nt.nodes.new('ShaderNodeNormalMap');nm.inputs['Strength'].default_value=bump;nt.links.new(im('nor_gl','Non-Color').outputs[0],nm.inputs['Color']);nt.links.new(nm.outputs[0],b.inputs['Normal']);return m
def box(n,c,s,m,bev=0):
    bpy.ops.mesh.primitive_cube_add(size=1,location=c);o=bpy.context.object;o.name=n;o.scale=s;bpy.ops.object.transform_apply(location=False,scale=True);o.data.materials.append(m)
    if bev:b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=3
    return o
def sph(n,c,r,m,seg=12):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r,location=c,segments=seg,ring_count=seg//2+1);o=bpy.context.object;o.name=n;o.data.materials.append(m);bpy.ops.object.shade_smooth();return o
def light(n,t,c,e,col,size=.2,aim=None,spot=60):
    d=bpy.data.lights.new(n,t);d.energy=e;d.color=col
    if t=='AREA':d.size=size
    else:d.shadow_soft_size=size
    if t=='SPOT':d.spot_size=math.radians(spot);d.spot_blend=.5
    o=bpy.data.objects.new(n,d);o.location=c;C.objects.link(o)
    if aim:o.rotation_euler=(Vector(aim)-Vector(c)).to_track_quat('-Z','Y').to_euler()
    return o
random.seed(4)
nieve=texmat('nieve','snow_02',.35,1.0,.9);ladr=texmat('ladrillo','brick_wall_001',.5,.55,1.)
# suelo con relieve
bpy.ops.mesh.primitive_grid_add(x_subdivisions=220,y_subdivisions=220,size=50,location=(0,8,0));g=bpy.context.object;g.name='suelo';g.data.materials.append(nieve)
c=np.empty(len(g.data.vertices)*3,np.float32);g.data.vertices.foreach_get('co',c);c=c.reshape(-1,3);x,y=c[:,0],c[:,1]+8
h=.05*np.sin(x*.9+1)*np.cos(y*.7)+.03*np.sin(x*2.3+y*1.7)+.02*np.sin(y*4.1-x*1.1);lat=np.clip((np.abs(x)-2.2)/2,0,1)*.22;h=h*.5+lat
for r in(-.78,.78):h-=.07*np.exp(-((x-r-.05*np.sin(y*.5))/.13)**2)*(y>-2)
c[:,2]=h-.02;g.data.vertices.foreach_set('co',c.ravel());bpy.ops.object.shade_smooth()
osc=mat('oscuro',(.02,.02,.025),.5);blanco=mat('revoco',(.55,.52,.48),.9);nv=mat('nievelisa',(.8,.82,.86),.8);madera=mat('madera',(.10,.05,.03),.6)
cal=mat('ventana',(1,.6,.25),.5,(1,.55,.2),5);
# casa a la izquierda y garaje detrás
box('muro',(-4.6,-2,2),(.4,9,4.4),ladr);box('garaje',(0,-5.2,1.9),(9,.4,4.2),blanco)
for i in range(5):box('puerta',(0,-4.97,.3+i*.5),(3.4,.08,.46),mat('puertag',(.32,.33,.35),.5),.02)
box('vent',(-4.38,1.2,1.75),(.06,1.1,1.2),cal);box('marco',(-4.36,1.2,1.75),(.05,.06,1.2),blanco);box('marco2',(-4.36,1.2,1.75),(.05,1.1,.06),blanco);box('alf',(-4.3,1.2,1.1),(.22,1.3,.08),nv,.03)
box('alero',(-4.35,-2,4.1),(1.1,9.2,.25),nv,.1)
# cargador de pared
wb=box('wallbox',(-4.33,-1.75,1.25),(.13,.17,.36),mat('wbblanco',(.85,.85,.87),.15),.03);led=box('wbled',(-4.255,-1.75,1.27),(.01,.018,.24),mat('verde',(.1,1,.3),.4,(.05,1,.2),14))
# luces de Navidad en el alero y el seto
cols=[(1,.05,.03),(.05,1,.12),(.08,.25,1),(1,.55,.05),(1,.1,.6)];lm=[mat(f'luz{i}',c_,.4,c_,26) for i,c_ in enumerate(cols)]
k=0
for i in range(40):
    y=-6+i*.22;sph('lz',(-4.0+.06*math.sin(i),y,3.72-.16*abs(math.sin(i*.55))),.035,lm[k%5],8);k+=1
for i in range(26):
    sph('lz',(-4.33,.55+1.3*(i%13)/12,1.05 if i<13 else 2.45),.024,lm[k%5],8);k+=1
for i in range(34):
    sph('lz',(-4.1+i*.25,-4.86,3.0-.22*abs(math.sin(i*.42))),.032,lm[k%5],8);k+=1
# corona en la pared del garaje y muñeco de nieve (mira a Papá Noel cuando él no lo ve)
bpy.ops.mesh.primitive_torus_add(major_radius=.27,minor_radius=.075,location=(-2.75,-4.88,1.95),rotation=(math.pi/2,0,0));bpy.context.object.data.materials.append(mat('corona',(.015,.07,.02),.9))
for i in range(12):
    a=i*math.pi/6;sph('lz',(-2.75+.27*math.cos(a),-4.80,1.95+.27*math.sin(a)),.022,lm[(0,3)[i%2]],8)
MN=bpy.data.objects.new('Muneco',None);C.objects.link(MN);MC_=bpy.data.objects.new('MunecoCabeza',None);C.objects.link(MC_);MC_.parent=MN;MC_.location=(0,0,1.28)
nmu=texmat('nievem','snow_02',1.2,1.1,.6);carb=mat('carbon',(.01,.01,.01),.5);zan=mat('zanahoria',(.9,.22,.02),.5)
def m_(o,par):o.parent=par;return o
m_(sph('mn1',(0,0,.36),.43,nmu,32),MN);m_(sph('mn2',(0,0,.90),.32,nmu,32),MN)
m_(sph('mn3',(0,0,.0),.225,nmu,32),MC_)
for x_ in(-.08,.08):m_(sph('mno',(x_,-.20,.05),.027,carb,12),MC_)
for i in range(5):a=(i-2)*.32;m_(sph('mnb',(.115*math.sin(a),-.195-.012*math.cos(a),-.075-.03*math.cos(a)+.0),.014,carb,8),MC_)
bpy.ops.mesh.primitive_cone_add(vertices=14,radius1=.032,depth=.26,location=(0,-.32,0),rotation=(math.pi/2,0,0));bpy.context.object.data.materials.append(zan);m_(bpy.context.object,MC_)
for z_ in(.78,.92,1.05):m_(sph('mnc',(0,-.315+abs(z_-.9)*.12,z_),.022,carb,8),MN)
bpy.ops.mesh.primitive_torus_add(major_radius=.20,minor_radius=.05,location=(0,0,1.13));bpy.context.object.data.materials.append(mat('bufanda',(.75,.02,.02),.9));m_(bpy.context.object,MN)
bpy.ops.mesh.primitive_cylinder_add(radius=.15,depth=.22,location=(0,0,.29));bpy.context.object.data.materials.append(carb);m_(bpy.context.object,MC_)
bpy.ops.mesh.primitive_cylinder_add(radius=.24,depth=.025,location=(0,0,.185));bpy.context.object.data.materials.append(carb);m_(bpy.context.object,MC_)
for sx in(-1,1):
    bpy.ops.mesh.primitive_cylinder_add(radius=.013,depth=.55,location=(sx*.5,0,1.08),rotation=(0,sx*1.05,0));bpy.context.object.data.materials.append(madera);m_(bpy.context.object,MN)
# calle: seto nevado, vecinos, árboles con luces, farola
seto=mat('seto',(.018,.04,.016),.9)
for sx in(-1,1):
    b=box('seto',(sx*5.2,11.5,.6),(6.4,1,1.2),seto,.2);box('setonieve',(sx*5.2,11.5,1.26),(6.3,1.02,.2),nv,.09)
    for i in range(26):sph('lz',(sx*(2.2+i*.24),10.96,1.0+.12*math.sin(i*.9)),.032,lm[k%5],8);k+=1
for j,(cx,cy,w,hh) in enumerate([(-7,24,7,5),(2.2,26,7,4.4),(11,24,7,5.4)]):
    box('casa',(cx,cy,hh/2),(w,5,hh),blanco)
    bpy.ops.mesh.primitive_cone_add(vertices=4,radius1=w*.82,depth=2.4,location=(cx,cy,hh+1.15),rotation=(0,0,math.pi/4));bpy.context.object.data.materials.append(nv);bpy.context.object.scale=(1,.8,1)
    for a in(-1.9,0,1.9):
        for z in(1.4,3.4):
            if (j*7+int(a*3)+int(z*2))%3:box('v',(cx+a,cy-2.53,z),(.9,.06,1.1),cal)
    for i in range(30):sph('lz',(cx-w/2+i*w/29,cy-2.75,hh-.05-.12*abs(math.sin(i*.6))),.05,lm[k%5],8);k+=1
pin=mat('pino',(.015,.05,.025),.9)
def abeto(cx,cy,H,luces):
    global k
    for i in range(6):
        r=H*.30*(1-i/6.6);z=H*(.18+i*.135)
        bpy.ops.mesh.primitive_cone_add(vertices=22,radius1=r,radius2=r*.18,depth=H*.24,location=(cx,cy,z));o=bpy.context.object;o.data.materials.append(pin)
        for v in o.data.vertices:v.co.x*=1+random.uniform(-.14,.14);v.co.y*=1+random.uniform(-.14,.14);v.co.z+=random.uniform(-.05,.05)*H*.3
        bpy.ops.mesh.primitive_cone_add(vertices=22,radius1=r*.8,radius2=r*.17,depth=H*.17,location=(cx,cy,z+H*.045));bpy.context.object.data.materials.append(nv)
    if luces:
        for i in range(70):
            t=i/70;a=t*40;r=H*.29*(1-t*.93);global_=0;sph('lz',(cx+r*math.cos(a),cy+r*math.sin(a),H*(.12+t*.82)),.045,lm[i%5],8)
        sph('estrella',(cx,cy,H*1.0),.14,mat('estrella',(1,.8,.3),.3,(1,.75,.25),30),10)
abeto(-3.4,13.6,5.2,True);abeto(5.6,14.5,6,False);abeto(-8,16,6.5,False);abeto(3.1,17.5,5,True);abeto(9,17,7,False)
bpy.ops.mesh.primitive_cylinder_add(radius=.06,depth=5,location=(3.6,9.8,2.5));bpy.context.object.data.materials.append(osc);box('fbrazo',(3.2,9.8,4.95),(.9,.07,.07),osc);box('fcab',(2.8,9.8,4.9),(.5,.2,.1),osc);box('flamp',(2.8,9.8,4.84),(.42,.15,.03),mat('farola',(1,.7,.4),.4,(1,.62,.28),60))
light('Lfarola','SPOT',(2.8,9.8,4.75),950,(1,.68,.38),.15,(1.6,7.2,0),125)
light('Lvent','AREA',(-4.2,1.2,1.8),45,(1,.62,.3),1.0,(0,0,.8));light('Lalero','AREA',(-3.7,-2.2,3.6),42,(1,.72,.5),.6,(-1.6,-2.0,.6))
light('Lluna','SUN',(0,0,20),.22,(.55,.7,1),.05,(4,9,0));light('Lverde','POINT',(-4.0,-1.75,1.25),3,(.1,1,.3),.05)
# faros del coche (apagados al empezar)
for sx in(-1,1):light(f'Lfaro{sx}','SPOT',(sx*.68,2.45,.66),0,(.86,.93,1),.05,(sx*.5,8.5,.75),70)
# cielo
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.0065,.011,.026,1);w.node_tree.nodes['Background'].inputs[1].default_value=1.0
# coche
antes=set(bpy.data.objects);bpy.ops.import_scene.gltf(filepath=W+'obj/5ef9b845.glb');bpy.context.view_layer.update()
nu=[o for o in bpy.data.objects if o not in antes];ms=[o for o in nu if o.type=='MESH'];K=4.69/525.84;T=Matrix.Translation((0,0,.672))@Matrix.Scale(K,4)
fuera=[]
for o in ms:
    mw=o.matrix_world.copy();o.parent=None;o.data.transform(T@mw);o.matrix_world=Matrix()
for o in nu:
    if o.type!='MESH':bpy.data.objects.remove(o)
P=np.concatenate([np.array([v.co for v in o.data.vertices]) for o in ms]);print('INFO coche',P.min(0),P.max(0))
for o in ms:
    q=np.array([v.co for v in o.data.vertices]);print('INFO',o.name[:32],np.round(q.min(0),2),np.round(q.max(0),2)) if any(t in o.name for t in('light','tembus','head')) else 0
cr=[o for o in ms if 'glass' in o.name];ot=[o for o in ms if o not in cr]
for n,l in(('C_coche',ot),('C_cristal',cr)):
    bpy.ops.object.select_all(action='DESELECT')
    for o in l:o.select_set(True)
    bpy.context.view_layer.objects.active=l[0];bpy.ops.object.join();bpy.context.object.name=n
p=bpy.data.materials['primary'];b=next(x for x in p.node_tree.nodes if x.type=='BSDF_PRINCIPLED')
for l in list(b.inputs['Base Color'].links):p.node_tree.links.remove(l)
b.inputs['Base Color'].default_value=(.62,.64,.67,1);b.inputs['Metallic'].default_value=.1;b.inputs['Roughness'].default_value=.28;b.inputs['Coat Weight'].default_value=1;b.inputs['Coat Roughness'].default_value=.04
faro=mat('faroluz',(1,1,1),.3,(.85,.93,1),0)
# trineo
antes=set(bpy.data.objects);bpy.ops.import_scene.gltf(filepath=W+'obj/00dfee50.glb');bpy.context.view_layer.update()
nu=[o for o in bpy.data.objects if o not in antes];ms=[o for o in nu if o.type=='MESH'];K=3.1/946.4
tr=bpy.data.objects.new('Trineo',None);C.objects.link(tr)
for o in ms:
    mw=o.matrix_world.copy();o.parent=None;o.data.transform(Matrix.Scale(K,4)@Matrix.Translation((0,0,168.5))@mw);o.matrix_world=Matrix();o.parent=tr;o.name='T_'+o.name[:8]
for o in nu:
    if o.type!='MESH':bpy.data.objects.remove(o)
# enchufe y luces del trineo (tira LED y pantalla de batería)
tl=mat('trineoled',(1,.1,.05),.4,(1,.05,.02),6)
def hijo(o):o.parent=tr;return o
hijo(box('T_enchufe',(-.45,-.62,.62),(.17,.07,.17),osc,.02));hijo(box('T_aro',(-.45,-.665,.62),(.12,.012,.12),tl,.03))
hijo(box('T_led',(.05,-.60,.30),(1.5,.02,.03),tl))
bpy.ops.file.pack_all();bpy.ops.wm.save_as_mainfile(filepath=W+'bl/escena.blend')
