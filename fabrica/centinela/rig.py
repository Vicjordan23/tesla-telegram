"""Prepara Papá Noel y el reno con esqueleto propio y los guarda en bl/*.blend"""
import bpy,sys,math,numpy as np
from mathutils import Vector
import os
RAIZ=os.environ.get('CENT_W','/home/user/w/')
def segd(P,a,b):
    a=np.array(a);b=np.array(b);ab=b-a;t=np.clip(((P-a)@ab)/(ab@ab),0,1)
    return np.linalg.norm(P-(a+t[:,None]*ab),axis=1)
def coords(o):
    c=np.empty(len(o.data.vertices)*3,np.float32);o.data.vertices.foreach_get('co',c);return c.reshape(-1,3)
def bake(o):
    mw=o.matrix_world.copy();o.parent=None;o.data.transform(mw);o.matrix_world.identity()
def armature(name,bones):
    a=bpy.data.armatures.new(name);o=bpy.data.objects.new(name,a);bpy.context.scene.collection.objects.link(o)
    bpy.context.view_layer.objects.active=o;bpy.ops.object.mode_set(mode='EDIT')
    for n,(h,t,p) in bones.items():
        b=a.edit_bones.new(n);b.head=h;b.tail=t
        if p:b.parent=a.edit_bones[p]
    bpy.ops.object.mode_set(mode='OBJECT')
    for b in o.pose.bones:b.rotation_mode='XYZ'
    return o
def weights(o,arm,W):
    names=list(W);M=np.stack([W[n] for n in names],1);M=M/np.maximum(M.sum(1,keepdims=True),1e-9)
    for j,n in enumerate(names):
        g=o.vertex_groups.new(name=n);q=np.round(M[:,j]*40).astype(int)
        for v in range(1,41):
            idx=np.nonzero(q==v)[0]
            if len(idx):g.add(idx.tolist(),v/40,'REPLACE')
    o.parent=arm;m=o.modifiers.new('arm','ARMATURE');m.object=arm;m.use_deform_preserve_volume=False
def limpia():
    for o in list(bpy.data.objects):
        if o.type=='EMPTY' or o.name.startswith('Ico'):bpy.data.objects.remove(o)
def santa():
    bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=RAIZ+'obj/a682b18f.glb');bpy.context.view_layer.update()
    ms=[o for o in bpy.data.objects if o.type=='MESH']
    for o in ms:bake(o)
    limpia()
    for clave in('TOP','Santa_Skin','SHOE_LEFT','SHOE_RIGHT'):   # une los trozos y suelda las costuras antes de simplificar
        l=[o for o in ms if clave in o.name];bpy.ops.object.select_all(action='DESELECT')
        for o in l:o.select_set(True)
        bpy.context.view_layer.objects.active=l[0]
        if len(l)>1:bpy.ops.object.join();ms=[o for o in ms if o not in l[1:]]
        bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.mesh.remove_doubles(threshold=.00005);bpy.ops.object.mode_set(mode='OBJECT')
    sk=next(o for o in ms if 'Santa_Skin' in o.name);import bmesh   # la piel tapada por la ropa se quita para que no asome
    bm=bmesh.new();bm.from_mesh(sk.data);bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.z<1.47 and not(abs(v.co.x)>.375 and v.co.z<1.02)],context='VERTS');bm.to_mesh(sk.data);bm.free()
    B={'hips':((0,0,.93),(0,0,1.06),None),'spine':((0,0,1.06),(0,0,1.25),'hips'),'chest':((0,0,1.25),(0,.01,1.47),'spine'),
       'neck':((0,.03,1.47),(0,.02,1.56),'chest'),'head':((0,.02,1.56),(0,.02,1.78),'neck'),'mos':((0,-.09,1.575),(0,-.15,1.575),'head'),
       'eyeL':((-.03,-.088,1.63),(-.03,-.13,1.63),'head'),'eyeR':((.03,-.088,1.63),(.03,-.13,1.63),'head'),
       'browL':((-.04,-.09,1.65),(-.04,-.13,1.65),'head'),'browR':((.04,-.09,1.65),(.04,-.13,1.65),'head')}
    for s,x in (('L',-1),('R',1)):
        B['up'+s]=((x*.17,.0,1.40),(x*.31,.0,1.165),'chest');B['lo'+s]=((x*.31,.0,1.165),(x*.415,-.06,.935),'up'+s);B['hand'+s]=((x*.415,-.06,.935),(x*.44,-.12,.76),'lo'+s)
        B['th'+s]=((x*.10,0,.90),(x*.125,-.02,.50),'hips');B['sh'+s]=((x*.125,-.02,.50),(x*.14,.03,.09),'th'+s);B['ft'+s]=((x*.14,.03,.09),(x*.15,-.13,.03),'sh'+s)
    arm=armature('SantaRig',B)
    R={'hips':.20,'spine':.23,'chest':.21,'neck':.08,'head':.12}
    for s in 'LR':R.update({'up'+s:.085,'lo'+s:.07,'hand'+s:.05,'th'+s:.10,'sh'+s:.085,'ft'+s:.07})
    def gen(P,allow,p=7):
        Q=P.copy();Q[:,1]*=.9;W={}
        for n in allow:
            h,t,_=B[n];d=segd(Q,h,t)/R[n];W[n]=1/np.maximum(d,.05)**p
        for s,x in (('L',-1),('R',1)):
            for n in allow:
                if n.endswith(s) and n not in('spine',):W[n]=W[n]*(P[:,0]*x>-.02)
        return W
    def lado(P,W,arms):
        z=P[:,2];lim=.235+np.clip(1.07-z,0,.4)*.15;k=np.clip((np.abs(P[:,0])-lim)/.03+.5,0,1);b=np.clip((1.33-z)/.08,0,1)   # b=1 por debajo de la axila
        for a in W:W[a]=W[a]*(1-b+b*(k if a in arms else 1-k))+0*z
        return W
    legs=['thL','shL','ftL','thR','shR','ftR'];arms=['upL','loL','handL','upR','loR','handR'];tor=['hips','spine','chest','neck']
    for o in ms:
        if len(o.data.vertices)>14000:
            m=o.modifiers.new('dec','DECIMATE');m.ratio=.3 if len(o.data.vertices)>50000 else .6
            bpy.context.view_layer.objects.active=o;bpy.ops.object.modifier_apply(modifier='dec')
        P=coords(o);n=o.name;one=np.ones(len(P));z=P[:,2]
        if 'Eye_Left' in n:W={'eyeL':one}
        elif 'Eye_Right' in n:W={'eyeR':one}
        elif 'Eyebrow_Left' in n:W={'browL':one}
        elif 'Eyebrow_Right' in n:W={'browR':one}
        elif 'moustache' in n:W={'mos':one}
        elif 'Hat' in n:W={'head':one}
        elif 'Beard' in n:k=np.clip((z-1.30)/.22,0,1);W={'head':.35+.65*k,'chest':.65*(1-k)}
        elif 'Belt' in n:W={'spine':one*.5,'hips':one*.5}
        elif 'TROUSERS' in n:W=gen(P,['hips']+legs)
        elif 'SHOE_L' in n:W=gen(P,['shR','ftR'])
        elif 'SHOE_R' in n:W=gen(P,['shL','ftL'])
        elif 'TOP' in n:
            W=gen(P,tor+arms);low=np.clip((.98-z)/.2,0,1)*(np.abs(P[:,0])<.30)
            W=lado(P,W,arms)
            tot=sum(W.values());W['thL']=tot*low*.45*(P[:,0]<0);W['thR']=tot*low*.45*(P[:,0]>=0)
        else:
            W=gen(P,tor+['head']+arms+legs);hd=(z>1.52);W=lado(P,W,arms)
            for a in W:W[a]=np.where(hd,1. if a=='head' else 0.,W[a])
        weights(o,arm,W)
        o.name='S_'+n[:12]
        for p in o.data.polygons:p.use_smooth=True
    for m in bpy.data.materials:   # rojo más vivo
        if m.name.startswith(('material_11','Pants','material')) and m.use_nodes:
            bs=next(x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED');inp=bs.inputs['Base Color']
            if inp.links:
                src=inp.links[0].from_socket;h=m.node_tree.nodes.new('ShaderNodeHueSaturation');h.inputs['Saturation'].default_value=1.45;h.inputs['Value'].default_value=1.25
                m.node_tree.links.new(src,h.inputs['Color']);m.node_tree.links.new(h.outputs[0],inp)
    bpy.ops.file.pack_all();bpy.ops.wm.save_as_mainfile(filepath=RAIZ+'bl/santa.blend')
def reno():
    bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=RAIZ+'obj/5d6c6d19.glb');bpy.context.view_layer.update()
    ms=[o for o in bpy.data.objects if o.type=='MESH']
    from mathutils import Matrix
    K=.0145;T=Matrix.Rotation(math.radians(90),4,'Z')@Matrix.Scale(K,4)@Matrix.Translation((0,0,1.9))   # mira hacia -Y
    for o in ms:bake(o);o.data.transform(T)
    limpia()
    cuerpo=[o for o in ms if o.name in('Object_2','Object_3')];ojos=[o for o in ms if o.name in('Object_4','Object_5')]
    bpy.ops.object.select_all(action='DESELECT')
    for o in cuerpo:o.select_set(True)
    bpy.context.view_layer.objects.active=cuerpo[0];bpy.ops.object.join();c=cuerpo[0];c.name='D_cuerpo';ms=[c]+ojos
    f=lambda x,z:(0,x*K,(z+1.9)*K)
    # leer posiciones reales
    P=coords(c);print('INFO reno',P.min(0),P.max(0))
    B={'body':(f(10,75),f(-25,72),None),'neck':(f(-32,76),f(-48,103),'body'),'head':(f(-48,103),f(-71,96),'neck')}
    zz=(P[:,2]<.25);print('INFO patas',[ (np.round(P[zz&(P[:,0]*sx>0)&((P[:,1]*sy)>0)].mean(0),2)) for sx in(-1,1) for sy in(-1,1) if (zz&(P[:,0]*sx>0)&((P[:,1]*sy)>0)).any()])
    for s,x in(('L',-.12),('R',.13)):
        B['fu'+s]=((x,-.36,.80),(x,-.38,.44),'body');B['fl'+s]=((x,-.38,.44),(x,-.39,0),'fu'+s)
        B['bu'+s]=((x,.30,.80),(x,.42,.50),'body');B['bl'+s]=((x,.42,.50),(x,.35,0),'bu'+s)
    arm=armature('RenoRig',B);R={'body':.26,'neck':.13,'head':.09}
    W={}
    for n,(h,t,_) in B.items():W[n]=1/np.maximum(segd(P,h,t)/R.get(n,.07),.05)**6
    for n in W:
        if n[:2] in('fu','fl','bu','bl'):W[n]=W[n]*((P[:,0]>0)==(n[-1]=='R'))*(P[:,2]<.95)
    cab=P[:,2]>1.62   # cuernos y orejas van con la cabeza
    for n in W:W[n]=np.where(cab,1. if n=='head' else 0.,W[n])
    weights(c,arm,W)
    for o in ojos:
        q=coords(o);ce=q.mean(0);q=ce+(q-ce)*1.15+np.array([np.sign(ce[0]-P[P[:,2]>1.35][:,0].mean())*.002,0,0]);o.data.vertices.foreach_set('co',q.astype(np.float32).ravel())
    for o in ojos:o.name='D_ojo';weights(o,arm,{'head':np.ones(len(o.data.vertices))})
    # color por vértice: marrón, vientre y hocico claros, cuernos hueso, pezuñas oscuras
    N=np.empty(len(P)*3,np.float32);c.data.vertices.foreach_get('normal',N);N=N.reshape(-1,3)
    br=np.array([.115,.052,.022]);cl=np.array([.42,.31,.21]);hu=np.array([.30,.21,.12]);ne=np.array([.012,.009,.008])
    C=np.tile(br,(len(P),1));k=lambda a:np.clip(a,0,1)[:,None]
    C=C+(cl-C)*k((-N[:,2]-.25)*1.6)*(P[:,2]>.55)[:,None]*.8
    pecho=k((1.5-np.abs(P[:,2]-1.12)*3.2))*k(-N[:,1]*1.3);C=C+(cl-C)*pecho*.75
    y0=P[:,1].min();hoc=k(((y0+.17)-P[:,1])/.07)*(P[:,2]<1.62)[:,None];C=C+(cl*.9-C)*hoc*.8
    mask=np.zeros(len(P));np.maximum.at(mask,np.arange(len(P)),0)
    cu=(P[:,2]>1.70)|((P[:,2]>1.57)&(P[:,1]>y0+.36)&(np.abs(P[:,0])<.10)&(P[:,2]>1.62));C[cu]=hu
    C[P[:,2]<.07]=ne
    at=c.data.color_attributes.new('col','FLOAT_COLOR','POINT');at.data.foreach_set('color',np.c_[C,np.ones(len(P))].astype(np.float32).ravel())
    m=bpy.data.materials.new('pelo');m.use_nodes=True;nt=m.node_tree;bs=nt.nodes['Principled BSDF'];a=nt.nodes.new('ShaderNodeAttribute');a.attribute_name='col'
    no=nt.nodes.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=90;no.inputs['Detail'].default_value=8;mx=nt.nodes.new('ShaderNodeMix');mx.data_type='RGBA';mx.blend_type='MULTIPLY';mx.inputs[0].default_value=.75
    nt.links.new(a.outputs['Color'],mx.inputs[6]);cr=nt.nodes.new('ShaderNodeValToRGB');cr.color_ramp.elements[0].position=.35;cr.color_ramp.elements[1].position=.65;cr.color_ramp.elements[0].color=(.35,.35,.35,1);cr.color_ramp.elements[1].color=(1.5,1.5,1.5,1)
    nt.links.new(no.outputs[0],cr.inputs[0]);nt.links.new(cr.outputs[0],mx.inputs[7]);nt.links.new(mx.outputs[2],bs.inputs['Base Color']);bs.inputs['Roughness'].default_value=.75;bs.inputs['Sheen Weight'].default_value=.5
    c.data.materials.clear();c.data.materials.append(m)
    e=bpy.data.materials.new('ojo');e.use_nodes=True;b=e.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(.012,.006,.004,1);b.inputs['Roughness'].default_value=.04;b.inputs['Emission Color'].default_value=(.9,.55,.2,1);b.inputs['Emission Strength'].default_value=.02
    for o in ojos:o.data.materials.clear();o.data.materials.append(e)
    for o in ms:
        if o.name in bpy.data.objects:
            for p in o.data.polygons:p.use_smooth=True
    # nariz roja
    tip=P[np.argmin(P[:,1])];bpy.ops.mesh.primitive_uv_sphere_add(radius=.024,location=(float(tip[0]),tip[1]+.004,tip[2]+.012),segments=32,ring_count=16);nz=bpy.context.object;nz.name='D_nariz';nz.scale=(1.1,.85,.85);bpy.ops.object.transform_apply(location=True,scale=True);bpy.ops.object.shade_smooth()
    r=bpy.data.materials.new('nariz');r.use_nodes=True;b=r.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(.45,.004,.004,1);b.inputs['Roughness'].default_value=.12;b.inputs['Emission Color'].default_value=(1,.004,.002,1);b.inputs['Emission Strength'].default_value=.4
    nz.data.materials.append(r);weights(nz,arm,{'head':np.ones(len(nz.data.vertices))})
    # máscara de pelo largo: sin cuernos, nariz, ojos ni pezuñas
    g=c.vertex_groups.new(name='fur');ok=(~cu)&(P[:,2]>.10)&(P[:,1]>y0+.035);g.add(np.nonzero(ok)[0].tolist(),1,'REPLACE')
    print('INFO tip',tip,'y0',y0)
    bpy.ops.wm.save_as_mainfile(filepath=RAIZ+'bl/reno.blend')
santa() if sys.argv[1]=='santa' else reno()
