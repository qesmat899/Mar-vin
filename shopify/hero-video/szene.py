# Azizam-Hero „Licht der Nacht“: Flakon auf der Fensterbank, Scheinwerferlicht wandert durchs Glas. 1 Einheit = 1 cm.
import bpy, math, sys, os, numpy as np
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'material','')
a=dict(x.split('=') for x in sys.argv[1:])
fmt=a.get('fmt','q'); W,H=map(int,a.get('res','960x540').split('x')); spp=int(a.get('spp',48))
frames=eval(a.get('f','[0]')); N=int(a.get('N',144)); out=a.get('out','t'); only=a.get('only','')
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene; col=sc.collection
def obj(n,me,mat=None,smooth=True):
    o=bpy.data.objects.new(n,me); col.objects.link(o)
    if mat: me.materials.append(mat)
    if smooth: me.shade_smooth()
    return o
def mat(n):
    m=bpy.data.materials.new(n); m.use_nodes=True; t=m.node_tree; t.nodes.clear()
    return m,t,t.nodes.new('ShaderNodeOutputMaterial')
def nd(t,k,**kw):
    n=t.nodes.new(k)
    for q,v in kw.items():
        if q in n.inputs: n.inputs[q].default_value=v
        else: setattr(n,q,v)
    return n
def img(t,f,data=True):
    n=t.nodes.new('ShaderNodeTexImage'); n.image=bpy.data.images.load(D+f,check_existing=True)
    if data: n.image.colorspace_settings.name='Non-Color'
    return n
# --- Querschnitt: Achteck mit weichen Kanten (p-Norm der Halbebenen)
M=384; TH=np.linspace(0,2*np.pi,M,endpoint=False)
def ring(hw,hd,ch,p):
    k=math.sqrt(.5); planes=[((1,0),hw),((-1,0),hw),((0,1),hd),((0,-1),hd)]+[((sx*k,sy*k),(hw+hd-ch)*k) for sx in(1,-1) for sy in(1,-1)]
    s=sum(np.maximum((np.cos(TH)*n[0]+np.sin(TH)*n[1])/d,0)**p for n,d in planes)
    r=s**(-1/p); return np.stack([r*np.cos(TH),r*np.sin(TH)],1)
def loft(rings,flip=False,capb=True,capt=True):
    v=[];f=[]
    for xy,z in rings: v+= [(x,y,z) for x,y in xy]
    n=len(rings)
    for i in range(n-1):
        for j in range(M):
            q=(i*M+j,i*M+(j+1)%M,(i+1)*M+(j+1)%M,(i+1)*M+j); f.append(q[::-1] if flip else q)
    for i,z,up in ((0,rings[0][1],False),(n-1,rings[-1][1],True)):
        c=len(v); v.append((0,0,z))
        for j in range(M):
            t=(c,i*M+j,i*M+(j+1)%M); t=t if up else t[::-1]; f.append(t[::-1] if flip else t)
    return v,f
def mesh(n,parts):
    v=[];f=[]
    for pv,pf in parts:
        o=len(v); v+=pv; f+=[tuple(i+o for i in q) for q in pf]
    me=bpy.data.meshes.new(n); me.from_pydata(v,[],f); me.validate(); return me
def mix(A,B,t): return A*(1-t)+B*t
ss=lambda t:t*t*(3-2*t)
# Außenkörper
HW,HD,CH=3.0,1.62,.62
O=[]
for u in np.linspace(0,1,9):                       # Bodenkante gerundet
    e=.10*(1-math.sin(u*math.pi/2)); O.append((ring(HW-e,HD-e,CH,46),.10*(1-math.cos(u*math.pi/2))))
for z in np.linspace(.2,6.72,24): O.append((ring(HW,HD,CH,46),z))
circ=lambda r:np.stack([r*np.cos(TH),r*np.sin(TH)],1)
for u in np.linspace(.06,1,30):                     # Schulter läuft zum Hals
    b=ring(HW,HD,CH,46); s=u; k=.86
    zz=6.72+.10*min(1,u*8)+.36*(u**1.5)
    O.append((mix(b,circ(k),s**.92),zz))
O.append((circ(.84),7.26))
# Innenraum
I=[]; lvl=6.32
def inner(z):
    u=(z-1.28)/(6.75-1.28); w=2.02+.62*(1-(1-min(max(u,0),1))**3.2); r=ring(w,1.02+.10*min(max(u,0),1),.9,11)
    k=float(a.get('wave',1.7))*.011*min(max(u,0)*5,1)*min(max((lvl+.1-z)*3,0),1)
    d=np.sin(5*TH+1.7*z)+.8*np.sin(9*TH-2.3*z+1)+.6*np.sin(14*TH+3.4*z+2)+.5*np.sin(3*TH-4.1*z)
    return r*(1+k*d)[:,None]
for u in np.linspace(0.02,1,18):
    e=1-math.sin(u*math.pi/2); z=1.28+.55*(1-math.cos(u*math.pi/2)); I.append((inner(z)*(1-.42*e),z))
zs=list(np.linspace(1.86,lvl-.02,40)); I+=[(inner(z),z) for z in zs]
up=[(inner(lvl),lvl)]
for u in np.linspace(.03,1,16): up.append((mix(inner(lvl+.3*u),circ(.62),ss(u)**1.4),lvl+.02+.62*u))
# Glas: Außenhaut + Luftraum über der Flüssigkeit (Normalen zeigen in die Luft)
g,t,o=mat('Glas'); G=nd(t,'ShaderNodeBsdfGlass',IOR=1.5,Roughness=0.0); G.inputs['Color'].default_value=(.985,.995,.99,1); t.links.new(G.outputs[0],o.inputs[0])
def openloft(r,flip):
    v,f=loft(r,flip); return v[:-2],f[:(len(r)-1)*M]
top=openloft(up,True); vv,ff=top; c=len(vv); vv=vv+[(0,0,up[-1][1])]; ff=ff+[(c,(len(up)-1)*M+(j+1)%M,(len(up)-1)*M+j) for j in range(M)]
bot=mesh('Glas',[loft(O),(vv,ff)])
glas=obj('Glas',bot,g)
# Flüssigkeit: Grenzfläche Glas/Flüssigkeit IOR 1.36/1.5, Oberfläche gegen Luft 1.36
l,t,o=mat('Duft'); G=nd(t,'ShaderNodeBsdfGlass',Roughness=0.0); geo=nd(t,'ShaderNodeNewGeometry'); sp=nd(t,'ShaderNodeSeparateXYZ'); t.links.new(geo.outputs['Position'],sp.inputs[0])
gt=nd(t,'ShaderNodeMath',operation='GREATER_THAN'); gt.inputs[1].default_value=lvl-.004; t.links.new(sp.outputs[2],gt.inputs[0])
mr=nd(t,'ShaderNodeMapRange'); mr.inputs['To Min'].default_value=1.36/1.5; mr.inputs['To Max'].default_value=1.36; t.links.new(gt.outputs[0],mr.inputs[0]); t.links.new(mr.outputs[0],G.inputs['IOR']); t.links.new(G.outputs[0],o.inputs[0])
ab=nd(t,'ShaderNodeVolumeAbsorption',Density=float(a.get('dens',.24))); ab.inputs['Color'].default_value=(.995,.66,.17,1); t.links.new(ab.outputs[0],o.inputs['Volume'])
L=I+[(inner(lvl)*.9999,lvl)]+[(inner(lvl)*k,lvl) for k in (.99,.9)]
duft=obj('Duft',mesh('Duft',[loft(L)]),l)
# Steigrohr
r_,t,o=mat('Rohr'); G=nd(t,'ShaderNodeBsdfGlass',IOR=1.09,Roughness=.05); t.links.new(G.outputs[0],o.inputs[0])
cu=bpy.data.curves.new('Rohr','CURVE'); cu.dimensions='3D'; cu.bevel_depth=.075; cu.bevel_resolution=6; cu.resolution_u=24
s=cu.splines.new('BEZIER'); s.bezier_points.add(1)
for b,p,h1,h2 in ((s.bezier_points[0],(0,.1,6.25),(0,.1,7),(0,.1,4.4)),(s.bezier_points[1],(-1.45,.2,1.5),(-.75,.2,2.5),(-1.6,.2,1.2))): b.co=p; b.handle_left=h1; b.handle_right=h2
cu.use_fill_caps=True; ro=bpy.data.objects.new('Rohr',cu); col.objects.link(ro); cu.materials.append(r_)
# Etikett (Goldfolie auf der Vorderseite)
e,t,o=mat('Gold-Etikett'); im=img(t,'label.png',False); P=nd(t,'ShaderNodeBsdfPrincipled',Metallic=.55,Roughness=.30)
hs=nd(t,'ShaderNodeHueSaturation',Saturation=.95,Value=1.9); t.links.new(im.outputs[0],hs.inputs['Color']); t.links.new(hs.outputs[0],P.inputs['Base Color'])
bw=nd(t,'ShaderNodeRGBToBW'); bu=nd(t,'ShaderNodeBump',Strength=.35,Distance=.02); t.links.new(im.outputs[0],bw.inputs[0]); t.links.new(bw.outputs[0],bu.inputs['Height']); t.links.new(bu.outputs[0],P.inputs['Normal'])
tr=nd(t,'ShaderNodeBsdfTransparent'); mx=nd(t,'ShaderNodeMixShader'); t.links.new(im.outputs[1],mx.inputs[0]); t.links.new(tr.outputs[0],mx.inputs[1]); t.links.new(P.outputs[0],mx.inputs[2]); t.links.new(mx.outputs[0],o.inputs[0])
px=1/99.5; cx=800; zb=1258
X=[(620-cx)*px,(980-cx)*px]; Z=[(zb-1015)*px,(zb-725)*px]
me=bpy.data.meshes.new('Etikett'); y=-HD-.006; me.from_pydata([(X[0],y,Z[0]),(X[1],y,Z[0]),(X[1],y,Z[1]),(X[0],y,Z[1])],[],[(0,1,2,3)])
uv=me.uv_layers.new(); 
for i,q in enumerate(((0,0),(1,0),(1,1),(0,1))): uv.data[i].uv=q
et=obj('Etikett',me,e,False)
# Kappe
def lathe(n,prof,m,seg=160):
    v=[];f=[]
    for r,z in prof: v+=[(r*math.cos(i*2*math.pi/seg),r*math.sin(i*2*math.pi/seg),z) for i in range(seg)]
    for k in range(len(prof)-1):
        for i in range(seg): f.append((k*seg+i,k*seg+(i+1)%seg,(k+1)*seg+(i+1)%seg,(k+1)*seg+i))
    c=len(v); v+=[(0,0,prof[0][1]),(0,0,prof[-1][1])]; k=(len(prof)-1)*seg
    for i in range(seg): f+=[(c,(i+1)%seg,i),(c+1,k+i,k+(i+1)%seg)]
    me=bpy.data.meshes.new(n); me.from_pydata(v,[],f); return obj(n,me,m)
def rb(r,z0,z1,b,k=6):
    p=[(r-b+b*math.sin(u),z0+b-b*math.cos(u)) for u in np.linspace(0,math.pi/2,k)]; return p+[(r-b+b*math.cos(u),z1-b+b*math.sin(u)) for u in np.linspace(0,math.pi/2,k)]
w,t,o=mat('Weiß'); P=nd(t,'ShaderNodeBsdfPrincipled',Roughness=.32); P.inputs['Base Color'].default_value=(.80,.785,.76,1); P.inputs['Coat Weight'].default_value=.35; P.inputs['Coat Roughness'].default_value=.12; t.links.new(P.outputs[0],o.inputs[0])
go,t,o=mat('Gold'); P=nd(t,'ShaderNodeBsdfPrincipled',Metallic=1.0,Roughness=.16); P.inputs['Base Color'].default_value=(.95,.66,.27,1); t.links.new(P.outputs[0],o.inputs[0])
lathe('Hals',rb(.86,7.20,7.50,.03),go); lathe('Kappe',rb(1.03,7.50,9.50,.03),w); lathe('Ring',rb(1.045,9.49,9.74,.035),go)
lathe('Deckel',[(1.0,9.70)]+[(1.0*math.cos(u),9.73+.13*math.sin(u)) for u in np.linspace(0,1.45,14)],w)
for q in col.objects: q.location.z+=.03
# --- Fensterbank (Holz)
def box(n,x0,x1,y0,y1,z0,z1,m,bev=0):
    me=bpy.data.meshes.new(n); me.from_pydata([(x,y,z) for x in(x0,x1) for y in(y0,y1) for z in(z0,z1)],[],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)])
    ob=obj(n,me,m,False)
    if bev: md=ob.modifiers.new('b','BEVEL'); md.width=bev; md.segments=4
    return ob
def pbr(n,f,scale,rot=(0,0,0),val=1,sat=1,rough=(0,1),bump=1,tint=None):
    m,t,o=mat(n); P=nd(t,'ShaderNodeBsdfPrincipled'); tc=nd(t,'ShaderNodeTexCoord'); mp=nd(t,'ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1/scale,)*3; mp.inputs['Rotation'].default_value=rot
    t.links.new(tc.outputs['Object'],mp.inputs[0])
    A,R,Nn=img(t,f'tex/{f}_diff_2k.jpg',False),img(t,f'tex/{f}_rough_2k.jpg'),img(t,f'tex/{f}_nor_gl_2k.jpg')
    for q in(A,R,Nn): t.links.new(mp.outputs[0],q.inputs[0])
    hs=nd(t,'ShaderNodeHueSaturation',Saturation=sat,Value=val); t.links.new(A.outputs[0],hs.inputs['Color']); t.links.new(hs.outputs[0],P.inputs['Base Color'])
    mr=nd(t,'ShaderNodeMapRange'); mr.inputs['To Min'].default_value,mr.inputs['To Max'].default_value=rough; t.links.new(R.outputs[0],mr.inputs[0]); t.links.new(mr.outputs[0],P.inputs['Roughness'])
    nm=nd(t,'ShaderNodeNormalMap',Strength=bump); t.links.new(Nn.outputs[0],nm.inputs['Color']); t.links.new(nm.outputs[0],P.inputs['Normal']); t.links.new(P.outputs[0],o.inputs[0]); return m
holz=pbr('Holz',a.get('holz','oak_veneer_05'),40,val=float(a.get('hv',.30)),sat=.85,rough=(.25,.62),bump=.8)
bank=box('Bank',-90,90,-26,9,-4,0,holz,.25)
# --- Fenster: Rahmen dunkel, Wand links
wand=pbr('Wand','white_plaster_02',60,rot=(math.pi/2,0,0),val=.16,sat=.7,rough=(.6,1))
rahm,t,o=mat('Rahmen'); P=nd(t,'ShaderNodeBsdfPrincipled',Roughness=.42); P.inputs['Base Color'].default_value=(.016,.014,.013,1); t.links.new(P.outputs[0],o.inputs[0])
fx=float(a.get('fx',-7.5 if fmt=='q' else -6.4))
box('Wand',-120,fx-3.4,8.5,14,-5,90,wand,.3); box('RahmenL',fx-3.4,fx,10,15,-5,90,rahm,.25); box('RahmenU',fx,90,10,15,-5,1.6,rahm,.25)
# Fensterscheibe mit Regentropfen (unscharf)
rng=np.random.default_rng(7); dv=[];df=[]
tr_,t,o=mat('Tropfen'); G=nd(t,'ShaderNodeBsdfGlass',IOR=1.33,Roughness=0); t.links.new(G.outputs[0],o.inputs[0])
if a.get('regen','1')=='1':
    seg,rg=14,6
    for i in range(int(a.get('tr','420'))):
        r=min(.045+rng.exponential(.05),.26); x=rng.uniform(fx,34); z=rng.uniform(1.6,30); sx=rng.uniform(.8,1.1); sz=rng.uniform(1,1.35); b=len(dv)
        for k in range(rg):
            u=k/(rg-1)*math.pi/2; dv+=[(x+r*sx*math.cos(u)*math.cos(q),12.0-r*.55*math.sin(u),z+r*sz*math.cos(u)*math.sin(q)) for q in np.linspace(0,2*math.pi,seg,endpoint=False)]
        for k in range(rg-1):
            for j in range(seg): df.append((b+k*seg+j,b+k*seg+(j+1)%seg,b+(k+1)*seg+(j+1)%seg,b+(k+1)*seg+j))
        dv.append((x,12.0,z)); c=len(dv)-1; df+=[(c,b+(j+1)%seg,b+j) for j in range(seg)]
    me=bpy.data.meshes.new('Tropfen'); me.from_pydata(dv,[],df); tro=obj('Tropfen',me,tr_); tro.visible_shadow=False
# --- Welt: Nachtplatz
wd=bpy.data.worlds.new('w'); sc.world=wd; wd.use_nodes=True; t=wd.node_tree; bg=t.nodes['Background']; en=t.nodes.new('ShaderNodeTexEnvironment'); en.image=bpy.data.images.load(D+'hdr/h.hdr')
mp=t.nodes.new('ShaderNodeMapping'); tc=t.nodes.new('ShaderNodeTexCoord'); mp.inputs['Rotation'].default_value=(math.radians(float(a.get('tilt',8))),0,math.radians(float(a.get('rot',0)))); t.links.new(tc.outputs['Generated'],mp.inputs[0]); t.links.new(mp.outputs[0],en.inputs[0]); ml=t.nodes.new('ShaderNodeMix'); ml.data_type='RGBA'; ml.blend_type='MULTIPLY'; ml.inputs[0].default_value=1; ml.inputs[7].default_value=(.70,.86,1.25,1); t.links.new(en.outputs[0],ml.inputs[6]); t.links.new(ml.outputs[2],bg.inputs[0]); bg.inputs[1].default_value=float(a.get('env',.45))
# --- Licht
def area(n,loc,tgt,size,power,colr,vis=True):
    d=bpy.data.lights.new(n,'AREA'); d.shape='DISK'; d.size=size; d.energy=power; d.color=colr; ob=bpy.data.objects.new(n,d); col.objects.link(ob); ob.location=loc
    from mathutils import Vector
    ob.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); ob.visible_camera=vis; return ob
lampe=area('Lampe',(-34,-46,30),(0,0,5),16,0,(1,.72,.44),False)      # warme Zimmerlampe vorn links
kante=area('Kante',(26,-6,26),(0,0,5),7,0,(1,.80,.58),False)          # feines Kantenlicht rechts
sweep=area('Auto',(0,95,20),(0,0,4),float(a.get('ls',1.6)),0,(1,.62,.30),False)            # Scheinwerfer von draußen
sd=bpy.data.lights.new('Auto','SPOT'); sd.shadow_soft_size=float(a.get('ls',1.6))/2; sd.color=(1,.62,.30); sd.spot_size=math.radians(float(a.get('kegel',11))); sd.spot_blend=1; sweep.data=sd
# Reflektor hinter dem Flakon: nur durchs Glas sichtbar
k_,t,o=mat('Reflektor'); em=nd(t,'ShaderNodeEmission'); em.inputs['Color'].default_value=(1,.60,.25,1); gl=em.inputs['Strength']
tc=nd(t,'ShaderNodeTexCoord'); mp=nd(t,'ShaderNodeMapping'); gr=nd(t,'ShaderNodeTexGradient',gradient_type='SPHERICAL'); mu=nd(t,'ShaderNodeMath',operation='MULTIPLY'); vl=nd(t,'ShaderNodeValue'); mp.inputs['Scale'].default_value=(1/3.6,1,1/4.2)
t.links.new(tc.outputs['Object'],mp.inputs[0]); t.links.new(mp.outputs[0],gr.inputs[0]); pw=nd(t,'ShaderNodeMath',operation='POWER'); pw.inputs[1].default_value=1.5; t.links.new(gr.outputs[1],pw.inputs[0]); t.links.new(pw.outputs[0],mu.inputs[0]); t.links.new(vl.outputs[0],mu.inputs[1]); t.links.new(mu.outputs[0],gl); t.links.new(em.outputs[0],o.inputs[0])
me=bpy.data.meshes.new('Reflektor'); me.from_pydata([(-3.6,0,-4),(3.6,0,-4),(3.6,0,4),(-3.6,0,4)],[],[(0,1,2,3)]); re_=obj('Reflektor',me,k_,False); re_.location=(.9,4.6,3.6)
re_.visible_camera=False; re_.visible_diffuse=False; re_.visible_shadow=False; re_.visible_glossy=False
def E(x): x=min(max(x,0),1); return x*x*x*(x*(6*x-15)+10)
def setf(fr):
    u=fr/(N-1)
    s=E((u-.04)/.74)                                    # Scheinwerfer wandert rechts -> links
    ang=math.radians(-46+ (46-float(a.get('end',4)))*0 + s*(46+float(a.get('end',4))))
    R=95; loc=(-math.sin(ang)*R, math.cos(ang)*R, 34-6*s)
    from mathutils import Vector
    sweep.location=loc; sweep.rotation_euler=(Vector((0,0,4))-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    amp=E(u/.16)*(1-.12*E((u-.62)/.38)); sweep.data.energy=float(a.get('sw',420000))*amp; g0=math.exp(-((s-.66)/.20)**2); vl.outputs[0].default_value=float(a.get('rf',.8))*(.10+.75*g0*E(u/.2)+.50*E((u-.45)/.45)); re_.location.x=.9+2.2*(.7-s)
    lampe.data.energy=float(a.get('la',4200))*(.25+.75*E((u-.30)/.60)); kante.data.energy=float(a.get('ka',260))*(.35+.65*E((u-.3)/.6))
    c=E(u*.98)
    if fmt=='q': p0,p1=Vector((-10.5,-50,12.6)),Vector((-8.4,-45,11.4)); tg0,tg1=Vector((-7.0,0,1.35)),Vector((-6.5,0,1.5))
    else: p0,p1=Vector((-3.6,-47,12.6)),Vector((-1.9,-42.5,11.4)); tg0,tg1=Vector((0,0,.55)),Vector((0,0,.8))
    if 'cam' in a: p0=p1=Vector(eval(a['cam'])); tg0=tg1=Vector(eval(a['tgt']))
    p=p0.lerp(p1,c); tg=tg0.lerp(tg1,c); cam.location=p; cam.rotation_euler=(tg-p).to_track_quat('-Z','Y').to_euler(); cd.dof.focus_distance=(Vector((0,-1.6,4.5))-p).length
cd=bpy.data.cameras.new('c'); cam=bpy.data.objects.new('c',cd); col.objects.link(cam); sc.camera=cam
cd.sensor_fit='HORIZONTAL'; cd.sensor_width=36; cd.sensor_height=36; cd.lens=float(a.get('lens',51 if fmt=='q' else 98)); cd.dof.use_dof=True; cd.dof.aperture_fstop=float(a.get('fst',.045)); cd.dof.aperture_blades=0; cd.clip_end=2000
# Kaustik (MNEE)
if a.get('mnee','1')=='1':
    for ob in (glas,duft): ob.cycles.is_caustics_caster=True
    bank.cycles.is_caustics_receiver=True; sweep.data.cycles.is_caustics_light=True
# --- Render
sc.render.engine='CYCLES'; cy=sc.cycles; cy.device='CPU'; cy.samples=spp; cy.use_adaptive_sampling=True; cy.adaptive_threshold=float(a.get('thr',.03)); cy.max_bounces=int(a.get('mb',24)); cy.transmission_bounces=int(a.get('mb',24))-4; cy.glossy_bounces=8; cy.diffuse_bounces=2; cy.transparent_max_bounces=12; cy.caustics_reflective=True; cy.caustics_refractive=True; cy.blur_glossy=float(a.get('bg',0)); cy.sample_clamp_indirect=float(a.get('clamp',0))
cy.use_guiding=a.get('guide','0')=='1'; cy.use_surface_guiding=True; cy.use_volume_guiding=False; cy.use_denoising=a.get('dn','1')=='1'; cy.denoiser='OPENIMAGEDENOISE'; cy.denoising_input_passes='RGB_ALBEDO_NORMAL'
sc.render.use_persistent_data=True; sc.render.threads_mode='AUTO'
sc.render.resolution_x,sc.render.resolution_y=W,H; sc.render.resolution_percentage=100; sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=float(a.get('exp',0)); sc.render.image_settings.file_format='PNG'; sc.render.image_settings.color_depth='16' if a.get('d16') else '8'
if 'hide' in a:
    for n in a['hide'].split(','): bpy.data.objects[n].hide_render=True
import time
for fr in frames:
    p=f'{out}_{fr:04d}.png'
    if a.get('skip') and os.path.exists(p): continue
    setf(fr); cy.seed=fr if a.get('seed') else 0; sc.render.filepath=os.path.abspath(p); t0=time.time(); bpy.ops.render.render(write_still=True); print('BILD',fr,round(time.time()-t0,1),'s',flush=True)
if a.get('save'): bpy.ops.wm.save_as_mainfile(filepath=D+a['save'])
