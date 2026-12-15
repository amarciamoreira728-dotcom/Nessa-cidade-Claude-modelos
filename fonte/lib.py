import bpy,bmesh,math
_mats={}
def reset():
    _mats.clear()
    bpy.ops.wm.read_factory_settings(use_empty=True)

def mat(name,rgb,rough=0.6,metal=0.0):
    if name in _mats:return _mats[name]
    m=bpy.data.materials.new(name);m.use_nodes=True
    b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(rgb[0],rgb[1],rgb[2],1);b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal
    _mats[name]=m;return m
def box(name,loc,dim,m,bev=0.02,seg=2):
    bpy.ops.mesh.primitive_cube_add(location=loc);o=bpy.context.object;o.name=name;o.dimensions=dim
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    if bev>0:
        md=o.modifiers.new('b','BEVEL');md.width=min(bev,min(dim)/2.2);md.segments=seg;bpy.ops.object.modifier_apply(modifier='b')
    o.data.materials.append(m);return o
def cyl(name,loc,r,h,m,rot=(0,0,0),verts=24,bev=0.01):
    bpy.ops.mesh.primitive_cylinder_add(vertices=verts,radius=r,depth=h,location=loc,rotation=rot);o=bpy.context.object;o.name=name
    bpy.ops.object.transform_apply(location=False,rotation=True,scale=False)
    if bev>0:
        md=o.modifiers.new('b','BEVEL');md.width=min(bev,r/2);md.segments=2;bpy.ops.object.modifier_apply(modifier='b')
    o.data.materials.append(m);return o
def sph(name,loc,r,m,scale=(1,1,1)):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r,location=loc,segments=24,ring_count=14);o=bpy.context.object;o.name=name;o.scale=scale
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);bpy.ops.object.shade_smooth();o.data.materials.append(m);return o
def join(name):
    # junta por material: cada material vira uma malha separada (Roblox mantem 1 cor por MeshPart)
    groups={}
    for o in [o for o in bpy.context.scene.objects if o.type=='MESH']:
        k=o.data.materials[0].name if o.data.materials else 'x'
        groups.setdefault(k,[]).append(o)
    res=[]
    for k,objs in groups.items():
        bpy.ops.object.select_all(action='DESELECT')
        for o in objs:o.select_set(True)
        bpy.context.view_layer.objects.active=objs[0];bpy.ops.object.join();o=bpy.context.object
        o.name=name+'_'+k
        for p in o.data.polygons:p.use_smooth=False
        res.append(o)
    return res[0]
def export(name,outdir='.'):
    # Blender Z-up -> Roblox Y-up; metros -> studs (1m ~ 3.571 studs); 1 unidade Blender = 1 stud aqui
    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.export_scene.fbx(filepath=f'{outdir}/{name}.fbx',use_selection=True,apply_unit_scale=True,axis_forward='-Z',axis_up='Y',path_mode='COPY',embed_textures=False)
    objs=[o for o in bpy.context.scene.objects if o.type=='MESH']
    print(name,'partes',len(objs),'tris',sum(len(p.vertices)-2 for o in objs for p in o.data.polygons))
