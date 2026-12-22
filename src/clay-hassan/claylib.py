import bpy, math, random
from mathutils import Vector, noise, Matrix, Euler
V=Vector; pi_=math.pi
def hexc(h,a=1):
    h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    return tuple([(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4) for x in c]+[a])
_m={}
def clay(col,rough=.55,bump=.35,sss=.08,scale=1.0,spec=.4,coat=0):
    k=('c',col,rough,bump,sss,scale,spec,coat)
    if k in _m: return _m[k]
    m=bpy.data.materials.new('clay'+col); m.use_nodes=True; n=m.node_tree.nodes; l=m.node_tree.links
    b=n['Principled BSDF']; c=hexc(col)
    tc=n.new('ShaderNodeTexCoord')
    # thumb dents + fine grain
    n1=n.new('ShaderNodeTexNoise'); n1.inputs['Scale'].default_value=5*scale; n1.inputs['Detail'].default_value=2
    n2=n.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=60*scale; n2.inputs['Detail'].default_value=3
    w=n.new('ShaderNodeTexWave'); w.wave_type='RINGS'; w.inputs['Scale'].default_value=9*scale; w.inputs['Distortion'].default_value=5; w.inputs['Detail'].default_value=1
    for t in (n1,n2,w): l.new(tc.outputs['Object'],t.inputs['Vector'])
    a1=n.new('ShaderNodeMath'); a1.operation='MULTIPLY_ADD'; a1.inputs[1].default_value=.10; l.new(n2.outputs[0],a1.inputs[0]); l.new(n1.outputs[0],a1.inputs[2])
    a2=n.new('ShaderNodeMath'); a2.operation='MULTIPLY_ADD'; a2.inputs[1].default_value=.035; l.new(w.outputs[1],a2.inputs[0]); l.new(a1.outputs[0],a2.inputs[2])
    bp=n.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=bump; bp.inputs['Distance'].default_value=.12; l.new(a2.outputs[0],bp.inputs['Height']); l.new(bp.outputs[0],b.inputs['Normal'])
    r=n.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.3; r.color_ramp.elements[1].position=.7
    r.color_ramp.elements[0].color=(c[0]*.8,c[1]*.78,c[2]*.78,1); r.color_ramp.elements[1].color=(min(1,c[0]*1.08),min(1,c[1]*1.08),min(1,c[2]*1.08),1)
    l.new(n1.outputs[0],r.inputs[0]); l.new(r.outputs[0],b.inputs['Base Color'])
    b.inputs['Roughness'].default_value=rough; b.inputs['Specular IOR Level'].default_value=spec
    b.inputs['Subsurface Weight'].default_value=sss; b.inputs['Subsurface Scale'].default_value=.12; b.inputs['Coat Weight'].default_value=coat
    b.inputs['Subsurface Radius'].default_value=(1,.4,.25)
    _m[k]=m; return m
def emit(col,s):
    k=('e',col,s)
    if k in _m: return _m[k]
    m=bpy.data.materials.new('em'); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=hexc(col); b.inputs['Emission Color'].default_value=hexc(col); b.inputs['Emission Strength'].default_value=s
    _m[k]=m; return m
def gloss(col,r=.12):
    k=('g',col,r)
    if k in _m: return _m[k]
    m=bpy.data.materials.new('gl'); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=hexc(col); b.inputs['Roughness'].default_value=r; _m[k]=m; return m
def _fin(o,mat,parent,wob,smooth=True):
    me=o.data
    if wob and hasattr(me,'vertices'):
        s=random.random()*100
        for v in me.vertices:
            v.co+= noise.noise_vector(v.co*2.2+V((s,0,0)))*wob
    if smooth and hasattr(me,'polygons'):
        for p in me.polygons: p.use_smooth=True
    if mat: me.materials.append(mat)
    if parent: o.parent=parent
    return o
def empty(loc=(0,0,0),parent=None,rot=(0,0,0),s=1):
    o=bpy.data.objects.new('e',None); bpy.context.collection.objects.link(o); o.location=loc; o.rotation_euler=rot; o.scale=(s,s,s)
    if parent: o.parent=parent
    return o
def ball(r,loc,mat,parent=None,sc=(1,1,1),rot=(0,0,0),wob=.012,seg=40):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1,segments=seg,ring_count=seg//2,location=(0,0,0)); o=bpy.context.object
    for v in o.data.vertices: v.co=V((v.co.x*r*sc[0],v.co.y*r*sc[1],v.co.z*r*sc[2]))
    _fin(o,mat,parent,wob); o.location=loc; o.rotation_euler=rot; return o
def box(size,loc,mat,parent=None,bev=.05,rot=(0,0,0),wob=.008,cuts=0):
    bpy.ops.mesh.primitive_cube_add(size=1); o=bpy.context.object
    for v in o.data.vertices: v.co=V((v.co.x*size[0],v.co.y*size[1],v.co.z*size[2]))
    _fin(o,mat,parent,wob if min(size)>.02 else 0,False); o.location=loc; o.rotation_euler=rot
    b=o.modifiers.new('b','BEVEL'); b.width=min(bev,min(size)*.45); b.segments=4
    for p in o.data.polygons: p.use_smooth=True
    return o
def lathe(prof,mat,parent=None,loc=(0,0,0),a0=0,a1=math.tau,seg=64,sy=1,wob=.015,thick=0):
    full=abs(a1-a0-math.tau)<1e-4; vs=[];fs=[]; n=seg if full else seg+1
    for r,z in prof:
        for i in range(n):
            a=a0+(a1-a0)*i/seg; vs.append((r*math.cos(a),r*math.sin(a)*sy,z))
    for j in range(len(prof)-1):
        for i in range(seg):
            k=(i+1)%n; fs.append((j*n+i,j*n+k,(j+1)*n+k,(j+1)*n+i))
    me=bpy.data.meshes.new('l'); me.from_pydata(vs,[],fs); o=bpy.data.objects.new('l',me); bpy.context.collection.objects.link(o)
    _fin(o,mat,parent,wob); o.location=loc
    if thick:
        s=o.modifiers.new('s','SOLIDIFY'); s.thickness=thick; s.offset=1
        b=o.modifiers.new('b','BEVEL'); b.width=thick*.4; b.segments=3
    ss=o.modifiers.new('ss','SUBSURF'); ss.levels=1; ss.render_levels=1
    return o
def tube(pts,r,mat,parent=None,radii=None,res=8):
    cu=bpy.data.curves.new('t','CURVE'); cu.dimensions='3D'; cu.bevel_depth=r; cu.bevel_resolution=res; cu.use_fill_caps=True; cu.resolution_u=16
    sp=cu.splines.new('BEZIER'); sp.bezier_points.add(len(pts)-1)
    for i,p in enumerate(pts):
        q=sp.bezier_points[i]; q.co=p; q.handle_left_type=q.handle_right_type='AUTO'
        if radii: q.radius=radii[i]
    o=bpy.data.objects.new('t',cu); bpy.context.collection.objects.link(o); cu.materials.append(mat)
    if parent: o.parent=parent
    return o
_f={}
def text(s,size,loc,mat,parent=None,rot=(math.pi/2,0,0),ext=.04,bev=.012,font=None):
    cu=bpy.data.curves.new('x','FONT'); cu.body=s; cu.size=size; cu.extrude=ext; cu.bevel_depth=bev; cu.bevel_resolution=3; cu.align_x='CENTER'; cu.align_y='CENTER'
    if font:
        _f.setdefault(font,bpy.data.fonts.load(font)); cu.font=_f[font]
    o=bpy.data.objects.new('x',cu); bpy.context.collection.objects.link(o); cu.materials.append(mat); o.location=loc; o.rotation_euler=rot
    if parent: o.parent=parent
    return o
def light(kind,loc,e,col='#ffffff',size=1,target=None,sy=None,spot=60,blend=.6):
    d=bpy.data.lights.new('L',kind); d.energy=e; d.color=hexc(col)[:3]
    if kind=='AREA':
        d.size=size
        if sy: d.shape='RECTANGLE'; d.size_y=sy
    elif kind=='SPOT': d.spot_size=math.radians(spot); d.spot_blend=blend; d.shadow_soft_size=size
    elif kind=='POINT': d.shadow_soft_size=size
    o=bpy.data.objects.new('L',d); bpy.context.collection.objects.link(o); o.location=loc
    if target is not None: o.rotation_euler=(V(target)-V(loc)).to_track_quat('-Z','Y').to_euler()
    return o
def cam(loc,tgt,lens=50,focus=None,fs=2.8):
    d=bpy.data.cameras.new('C'); o=bpy.data.objects.new('C',d); bpy.context.collection.objects.link(o); o.location=loc
    o.rotation_euler=(V(tgt)-V(loc)).to_track_quat('-Z','Y').to_euler(); d.lens=lens; d.sensor_fit='VERTICAL'; d.sensor_height=36
    if focus is not None: d.dof.use_dof=True; d.dof.focus_distance=(V(focus)-V(loc)).length; d.dof.aperture_fstop=fs
    bpy.context.scene.camera=o; return o
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True); _m.clear(); _f.clear(); random.seed(7)
def setup(w,h,spp,world='#0b1230',ws=.35):
    s=bpy.context.scene; s.render.engine='CYCLES'; s.cycles.device='CPU'; s.cycles.samples=spp; s.cycles.use_denoising=True; s.cycles.denoiser='OPENIMAGEDENOISE'
    s.cycles.use_adaptive_sampling=True; s.cycles.adaptive_threshold=.04; s.cycles.max_bounces=5; s.cycles.diffuse_bounces=3; s.cycles.glossy_bounces=2; s.cycles.transmission_bounces=2
    s.cycles.sample_clamp_indirect=4; s.cycles.caustics_reflective=False; s.cycles.caustics_refractive=False; s.render.use_persistent_data=True
    s.render.resolution_x=w; s.render.resolution_y=h; s.render.image_settings.file_format='PNG'
    s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'
    wd=bpy.data.worlds.new('w'); s.world=wd; wd.use_nodes=True; b=wd.node_tree.nodes['Background']; b.inputs[0].default_value=hexc(world); b.inputs[1].default_value=ws
    return s
# ---------- people. feet at z=0, facing -Y, about 3.6 tall ----------
def person(loc=(0,0,0),rotz=0,skin='#c98b5e',top='#f3efe6',apron=None,legs='#3a3f4a',hair=None,haircol='#8d8a86',tache=None,beard=None,mood='happy',look=(0,0),arms=None,
           head_rot=(0,0,0),s=1,scarf=None,glasses=False,bun=False,hat=None,lean=0,fat=1.0,mouth_open=0,phone=False,long=False):
    P=empty(loc,rot=(lean,0,rotz),s=s); R={'root':P}
    sk=clay(skin,.5,.3,.18); tp=clay(top,.7,.45,.05); lg=clay(legs,.7,.4,.03); sh=clay('#2a2422',.45,.3,.02)
    f=fat
    for sx in (-1,1):
        L_=empty((sx*.28*f,0,1.0),P); R['legL' if sx>0 else 'legR']=L_; tube([(0,0,-.02),(0,0,-.5),(sx*.01,0,-.84)],.21,lg,L_,[1.1,1,.92]); ball(.25,(sx*.03,-.1,-.87),sh,L_,(1,1.45,.62))
    lathe([(0,.72),(.4*f,.74),(.56*f,.9),(.6*f,1.25),(.56*f,1.65),(.44*f,2.0),(.27*f,2.2),(.15,2.28),(0,2.3)],tp,P,sy=.82)
    if apron:
        ap=clay(apron,.65,.5,.05)
        lathe([(.63*f,.5),(.645*f,.9),(.665*f,1.25),(.625*f,1.6),(.53*f,1.86)],ap,P,a0=math.radians(205),a1=math.radians(335),sy=.85,thick=.035,seg=30)
        for sx in (-1,1): tube([(sx*.21*f,-.44*f,1.84),(sx*.2,-.31,2.1),(sx*.19,-.05,2.27)],.04,ap,P)
        tube([(-.56*f,-.3*f,1.32),(0,-.6*f,1.3),(.56*f,-.3*f,1.32)],.035,ap,P)
        box((.34,.05,.24),(0,-.585*f,1.05),ap,P,.03)
    if scarf: 
        sc=clay(scarf,.8,.7,.03); lathe([(.2,2.1),(.33,2.12),(.36,2.24),(.3,2.36),(.2,2.36)],sc,P,wob=.03)
    lathe([(.17,2.1),(.155,2.3),(.17,2.5)],sk,P)
    arms=arms or {}
    for sx,k in ((-1,'R'),(1,'L')):
        a=arms.get(k) or [(sx*.74*f,-.02,1.5),(sx*.72*f,-.16,1.02)]
        p0=(sx*.42*f,0,1.98); el,hd=a
        A_=empty(p0,P); R['arm'+k]=A_; q=lambda v:tuple(V(v)-V(p0))
        ball(.205,(0,0,-.01),tp,A_,(1,1,1)); tube([(0,0,0),q(el),q(hd)],.155,tp,A_,[1.2,1.05,.9])
        cd=(V(hd)-V(el)).normalized(); c_=ball(.165,q(V(hd)-cd*.03),tp,A_,(1,1,.55)); c_.rotation_euler=cd.to_track_quat('-Z','Y').to_euler()
        d=(V(hd)-V(el)).normalized(); h=empty(q(hd),A_); h.rotation_euler=d.to_track_quat('-Z','Y').to_euler()
        ball(.165,(0,0,-.1),sk,h,(1,.72,1.1))
        for i in range(3): tube([((i-1)*.09,0,-.2),((i-1)*.1,-.03,-.31),((i-1)*.09,-.07,-.37)],.05,sk,h)
        tube([(-sx*.13,-.03,-.06),(-sx*.2,-.07,-.17)],.05,sk,h); R['hand'+k]=h
    H=empty((0,-.02,2.42),P,rot=head_rot); R['head']=H
    ball(.66,(0,0,.6),sk,H,(1,.93,1.04),wob=.02,seg=56)
    for sx in (-1,1):
        ball(.15,(sx*.66,.02,.56),sk,H,(.55,.9,1.15)); ball(.08,(sx*.7,-.03,.56),clay('#a8643f' if skin!='#f1c9a5' else '#d98f73',.6,.3,.2),H,(.4,.7,1))
    ball(.135,(0,-.66,.5),clay(skin,.45,.2,.3),H,(1,.9,.95))
    ck=clay('#d9694a' if skin!='#7a4a30' else '#93492f',.6,.2,.2)
    for sx in (-1,1): ball(.13,(sx*.39,-.49,.38),ck,H,(1,.22,.75),rot=(0,0,sx*.65))
    blk=gloss('#0c0a0a',.08); wh=clay('#fbf8f1',.3,.05,.05); lx,lz=look
    for sx in (-1,1):
        ball(.155,(sx*.235,-.555,.72),wh,H,(1,.42,1.12),rot=(0,0,sx*.36),wob=0)
        R.setdefault('pup',[]); pe=empty((0,0,0),H); R['pup'].append(pe)
        ball(.088,(sx*.235+lx*.06,-.625,.72+lz*.06),blk,pe,(1,.35,1.1),rot=(0,0,sx*.3),wob=0)
        ball(.024,(sx*.235+lx*.06-.03,-.665,.755+lz*.06),emit('#ffffff',1.2),pe,wob=0,seg=12)
        # upper lid
        drop={'sad':.095,'happy':.13,'shock':.2,'smug':.045}[mood]
        ld=ball(.172,(sx*.235,-.548,.74),clay(skin,.5,.15,.18),H,(1.03,.45,1.05),rot=(0,0,sx*.36),wob=0)
        for v in ld.data.vertices:
            if v.co.z<drop-(.05*sx*v.co.x/.17 if mood=='sad' else 0)*1: v.co.z=max(v.co.z,drop-.0); v.co.y=max(v.co.y,-.055)
    R['blink']=[]
    for sx in (-1,1):
        b_=ball(.176,(sx*.235,-.55,.72),clay(skin,.5,.15,.18),H,(1.03,.46,1.12),rot=(0,0,sx*.36),wob=0); R['blink'].append(b_); b_.scale=(.001,.001,.001)
    bc=clay(haircol,.8,.7,.02); 
    bz={'sad':(1.02,.93),'happy':(.97,1.01),'shock':(1.06,1.1),'smug':(.93,1.0)}[mood]
    for sx in (-1,1): be=empty((0,0,0),H); R.setdefault('brow',[]).append(be); tube([(sx*.1,-.62,bz[0]),(sx*.24,-.62,(bz[0]+bz[1])/2+.04),(sx*.4,-.52,bz[1])],.05,bc,be,[.8,1.15,.7])
    mc=clay('#5a1d1a',.5,.1,.1)
    M=ball(.15,(0,-.555,.17),mc,H,(1.1,.45,1),rot=(.3,0,0)); tg=ball(.09,(0,-.05,-.07),clay('#d9604f',.5,.1,.2),M,(1.1,.5,.6),wob=0); tt=ball(.09,(0,-.035,.085),clay('#fbf8f1',.3,0,.05),M,(1.15,.5,.45),wob=0); R['mouth']=M; M.scale=(.001,.001,.001)
    if 1:
        c={'sad':.06,'happy':-.07,'shock':0,'smug':-.05}[mood]; sk2=.05 if mood=='smug' else 0
        R['smile']=tube([(-.17,-.565,.22-c),(0,-.61,.22+c*.4),(.17,-.565,.22-c+sk2)],.024,mc,H)
    if tache:
        t=clay(tache,.85,.9,.02); TE_=empty((0,0,0),H); R['tache']=TE_
        for sx in (-1,1):
            tube([(sx*.02,-.665,.375),(sx*.15,-.66,.36),(sx*.31,-.56,.27)],.085,t,TE_,[1,1.05,.3])
    if beard:
        t=clay(beard,.85,.9,.02)
        tube([(-.635,-.03,.62),(-.60,-.24,.24),(-.36,-.49,.0),(0,-.575,-.055),(.36,-.49,.0),(.60,-.24,.24),(.635,-.03,.62)],.135,t,H,[.5,.95,1.15,1.35,1.15,.95,.5],res=10)
        lathe([(0,-.09),(.3,-.06),(.52,.06),(.625,.2),(.655,.33)],t,H,a0=pi_+.05,a1=2*pi_-.05,sy=.95,thick=.04,seg=30)
        for sx in (-1,1): tube([(sx*.25,-.6,.31),(sx*.31,-.57,.18),(sx*.27,-.55,.04)],.05,t,H)
        tube([(-.27,-.6,.32),(-.12,-.655,.37),(0,-.675,.35),(.12,-.655,.37),(.27,-.6,.32)],.06,t,H)
    if hair:
        hc=clay(haircol,.8,.9,.02)
        if hair=='bald':
            for sx in (-1,1):
                for i in range(5):
                    a=math.radians(-6+i*24); ball(.17,(sx*.6*math.cos(a),.6*math.sin(a)+.02,.66-.03*i),hc,H,(.7,1,1.25),wob=.03)
        else:
            c=ball(.71,(0,.05,.66),hc,H,(1,.98,1.03),wob=.035,seg=56)
            import bmesh; bm=bmesh.new(); bm.from_mesh(c.data)
            kill=[v for v in bm.verts if (v.co.y<0 and v.co.z<.34-.25*abs(v.co.x)) or v.co.z<(-.55 if long else -.22)]
            bmesh.ops.delete(bm,geom=kill,context='VERTS'); bm.to_mesh(c.data); bm.free()
            so=c.modifiers.new('s','SOLIDIFY'); so.thickness=.07; so.offset=1; c.modifiers.new('ss','SUBSURF').render_levels=1
            if hair=='quiff':
                for i in range(6): ball(.2,((i-2.5)*.17,-.45+.02*abs(i-2.5),1.2+.06*math.sin(i)),hc,H,(.8,1.2,.9),rot=(-.5,0,(i-2.5)*.1),wob=.03)
            if hair=='curly':
                for i in range(34):
                    a=i*2.4; z=.1+.9*i/34; r=.72*math.sqrt(max(0,1-(z*.8)**2)); ball(.18,(r*math.cos(a),max(-.42,r*math.sin(a))+.08,.62+z*.75),hc,H,wob=.03,seg=20)
        if bun: ball(.3,(0,.2,1.42),hc,H,wob=.04)
        if long:
            for i in range(7): x=(i-3)*.2; tube([(x,.5,.6),(x*1.15,.58,.1),(x*1.1,.5,-.35)],.16,hc,H)
    if glasses:
        g=gloss('#2b2b33',.25)
        for sx in (-1,1):
            bpy.ops.mesh.primitive_torus_add(major_radius=.2,minor_radius=.025); o=bpy.context.object; o.parent=H; o.location=(sx*.24,-.68,.71); o.rotation_euler=(math.pi/2,0,sx*.25); o.data.materials.append(g)
            for p in o.data.polygons: p.use_smooth=True
    if hat=='shades' or hat=='spy':
        k_=gloss('#0b0b0e',.1)
        for sx in (-1,1): ball(.215,(sx*.245,-.63,.73),k_,H,(1.1,.28,.92),rot=(0,0,sx*.33),wob=0); tube([(sx*.43,-.55,.77),(sx*.6,-.25,.76),(sx*.68,.0,.7)],.03,k_,H)
        tube([(-.1,-.68,.77),(0,-.7,.79),(.1,-.68,.77)],.032,k_,H)
    if hat=='spy':
        hm=clay('#5b4636',.85,.8,.02); lathe([(0,1.0),(1.0,1.0),(1.05,1.04),(.98,1.07),(.62,1.1),(.6,1.4),(.45,1.56),(.18,1.5),(0,1.48)],hm,H,sy=.95); lathe([(.63,1.1),(.655,1.12),(.65,1.24),(.62,1.26)],clay('#1f1a18',.7,.5,0),H)
    if hat=='beanie':
        hm=clay(top,.85,1,.02,2); lathe([(.72,.82),(.74,.9),(.7,1.12),(.5,1.36),(.2,1.47),(0,1.48)],hm,H); lathe([(.7,.76),(.78,.78),(.78,.96),(.7,.98)],hm,H); ball(.17,(0,0,1.54),clay('#fbf3e4',.9,1,.02,2),H,wob=.04)
    if phone:
        h=R['handL']; box((.26,.05,.48),(0,-.13,-.34),gloss('#111318',.2),h,.04); box((.22,.01,.42),(0,-.158,-.34),emit('#9fd8ff',2.2),h,.01)
    return R

def talk(R,o):
    k=max(.001,o); R['mouth'].scale=(.75+.35*o if o>.05 else .001,1 if o>.05 else .001,k if o>.05 else .001); v=.001 if o>.05 else 1; R['smile'].scale=(v,v,v)
def blink(R,on):
    for b in R['blink']: b.scale=(1,1,1) if on else (.001,.001,.001)
    for q in R['pup']: q.scale=(.001,.001,.001) if on else (1,1,1)
def look(R,x,z,k=1):
    for p in R['pup']: p.location=(x*.075,abs(x)*.012,z*.06)
def brows(R,dz,tilt=0):
    for i,b in enumerate(R['brow']): b.location.z=dz; b.rotation_euler=(0,(-1 if i else 1)*tilt,0)
def star(r,loc,mat,parent=None,rot=(0,0,0),d=.16,me=None):
    if me is None:
        vs=[];n=10
        for y in (-d/2*r*2,d/2*r*2):
            for i in range(n):
                a=math.pi/2+i*math.pi/5; q=r if i%2==0 else r*.5; vs.append((q*math.cos(a),y,q*math.sin(a)))
        fs=[tuple(range(n)),tuple(reversed(range(n,2*n)))]+[(i,n+i,n+(i+1)%n,(i+1)%n) for i in range(n)]
        me=bpy.data.meshes.new('star'); me.from_pydata(vs,[],fs); me.materials.append(mat)
        for p in me.polygons: p.use_smooth=True
    o=bpy.data.objects.new('star',me); bpy.context.collection.objects.link(o); o.location=loc; o.rotation_euler=rot
    b=o.modifiers.new('b','BEVEL'); b.width=r*.16; b.segments=3
    if parent: o.parent=parent
    return o
