import bpy,sys,math,mathutils,bmesh
fn=sys.argv[sys.argv.index('--')+1];out=sys.argv[sys.argv.index('--')+2]
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.fbx(filepath=fn)
sc=bpy.context.scene;sc.render.engine='BLENDER_WORKBENCH';sc.display.shading.light='STUDIO';sc.display.shading.color_type='MATERIAL'
sc.display.shading.show_cavity=True;sc.render.resolution_x=640;sc.render.resolution_y=480
ms=[o for o in sc.objects if o.type=='MESH']
mn=[1e9]*3;mx=[-1e9]*3
for o in ms:
    for c in o.bound_box:
        w=o.matrix_world@mathutils.Vector(c)
        for i in range(3):mn[i]=min(mn[i],w[i]);mx[i]=max(mx[i],w[i])
ctr=[(mn[i]+mx[i])/2 for i in range(3)];R=max(mx[i]-mn[i] for i in range(3))
cam=bpy.data.objects.new('c',bpy.data.cameras.new('c'));sc.collection.objects.link(cam);sc.camera=cam
d=R*1.9;cam.location=(ctr[0]+d*0.7,ctr[1]-d*0.8,ctr[2]+d*0.35)
dr=mathutils.Vector(ctr)-cam.location;cam.rotation_euler=dr.to_track_quat('-Z','Y').to_euler()
sc.render.filepath=out;bpy.ops.render.render(write_still=True)
