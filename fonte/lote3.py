import sys,random,math;sys.path.insert(0,'.')
from lib import *
import bmesh
from mathutils import Vector,noise
def srgb(h):return tuple(((int(h[i:i+2],16)/255)**2.2) for i in(0,2,4))
M=lambda n,h,r=0.55,m=0:mat(n,srgb(h),r,m)
def tube(name,pts,radii,m,verts=10):
    # tronco/galho afunilado ao longo de pontos
    bm=bmesh.new();rings=[]
    for i,p in enumerate(pts):
        p=Vector(p);t=(Vector(pts[min(i+1,len(pts)-1)])-Vector(pts[max(i-1,0)])).normalized()
        a=Vector((1,0,0)) if abs(t.x)<0.9 else Vector((0,1,0));u=t.cross(a).normalized();v=t.cross(u).normalized()
        ring=[]
        for k in range(verts):
            ang=2*math.pi*k/verts;r=radii[i]*(1+0.12*noise.noise(Vector((p.x*0.7,p.y*0.7,p.z*0.7+k))))
            ring.append(bm.verts.new(p+u*math.cos(ang)*r+v*math.sin(ang)*r))
        rings.append(ring)
    for i in range(len(rings)-1):
        for k in range(verts):
            bm.faces.new((rings[i][k],rings[i][(k+1)%verts],rings[i+1][(k+1)%verts],rings[i+1][k]))
    bm.faces.new(rings[0][::-1]);bm.faces.new(rings[-1])
    me=bpy.data.meshes.new(name);bm.to_mesh(me);bm.free();o=bpy.data.objects.new(name,me);bpy.context.collection.objects.link(o)
    o.data.materials.append(m);return o
def blob(name,loc,r,m,seed,sq=0.8,detail=2,amp=0.35):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=detail,radius=r,location=loc);o=bpy.context.object;o.name=name
    for v in o.data.vertices:
        n=noise.noise(Vector((v.co.x*0.55+seed,v.co.y*0.55,v.co.z*0.55)))
        v.co*=1+amp*n;v.co.z*=sq
    o.data.materials.append(m);return o
# ---------- ARVORE (carvalho) ----------
reset();random.seed(11)
BARK=M('Tronco','5c4130',0.95);L1=M('FolhaEscura','2f6b36',0.85);L2=M('FolhaMedia','4a8f3f',0.85);L3=M('FolhaClara','79b24a',0.85)
# tronco com raizes e curva
tube('tronco',[(0,0,-0.3),(0.08,0.05,1.5),(0.35,0.1,3.4),(0.2,-0.2,5.2),(-0.2,-0.1,6.6)],[1.35,0.95,0.78,0.62,0.5],BARK,12)
for a in range(5):
    ang=a*2*math.pi/5+0.3;tube('raiz',[(math.cos(ang)*0.5,math.sin(ang)*0.5,0.7),(math.cos(ang)*1.4,math.sin(ang)*1.4,0.15),(math.cos(ang)*2.1,math.sin(ang)*2.1,-0.25)],[0.5,0.3,0.12],BARK,8)
# galhos principais
gal=[((-0.2,-0.1,6.2),(-2.6,-1.2,8.6),(-4.2,-1.4,10.6)),((-0.1,0,6.4),(2.8,0.8,8.8),(4.6,1.2,10.4)),((0,0,6.8),(0.4,2.6,9.4),(0.8,3.8,11.8)),((0,0,6.6),(-0.8,-2.8,9.0),(-1.4,-4.4,11.0)),((0,0,7.0),(0.2,0.2,10),(0.0,0.1,12.8))]
for g in gal:tube('galho',[g[0],((g[0][0]+g[1][0])/2,(g[0][1]+g[1][1])/2,(g[0][2]+g[1][2])/2+0.2),g[1],g[2]],[0.42,0.34,0.26,0.14],BARK,8)
# copa: varios aglomerados organicos em 3 tons
cl=[(-4.2,-1.4,11.6,3.4),(4.6,1.2,11.4,3.4),(0.8,3.8,12.8,3.2),(-1.4,-4.4,12.0,3.2),(0,0.1,14.0,3.6),(-2.4,1.6,13.4,3.0),(2.4,-1.8,13.6,3.0),(-0.4,-0.2,11.4,3.6),(-5.6,1.6,9.8,2.4),(5.8,-1.2,9.6,2.4),(2.8,3.4,10.6,2.4),(-3.0,-3.8,10.4,2.4)]
for i,(x,y,z,r) in enumerate(cl):
    mm=[L1,L2,L3][i%3];blob('copa',(x,y,z),r,mm,i*3.7)
    blob('copaB',(x+r*0.5,y-r*0.3,z+r*0.45),r*0.62,[L2,L3,L1][i%3],i*5.1+1)
join('Arvore');export('ArvoreRua')
# ---------- ESTANTE DE LIVROS (aberta) ----------
reset();random.seed(9)
W=M('Madeira','b98a58',0.55);D=M('MadeiraEscura','6b4a30',0.6)
box('lado_e',(0,-3.0,4.5),(1.8,0.3,9.0),W,0.04);box('lado_d',(0,3.0,4.5),(1.8,0.3,9.0),W,0.04)
box('fundo',(-0.8,0,4.5),(0.18,5.9,8.9),D,0.0)
box('topo',(0,0,9.1),(2.0,6.6,0.3),D,0.05);box('base',(0,0,0.35),(1.9,6.1,0.7),D,0.05)
niveis=[0.7+i*1.85 for i in range(5)]
for z in niveis[1:]:box('prateleira',(0,0,z),(1.7,5.7,0.2),D,0.02)
cores=['b8443c','3c5c96','3f8a4a','d6a83c','7a4a8a','e8e0d0','c9702f','2f8a8a','8a3a4e']
for i,z0 in enumerate(niveis[:-1]):
    z=z0+0.1;y=-2.7;lim=2.7 if i<3 else 1.0
    while y<lim-0.3:
        w=random.uniform(0.22,0.5);h=random.uniform(1.1,1.62);c=random.choice(cores)
        tilt=random.random()<0.08
        o=box('livro',(0.0,y+w/2,z+h/2),(1.1,w*0.94,h),M('L'+c,c,0.75),0.012)
        if tilt:o.rotation_euler=(0.25,0,0);o.location.z-=0.05
        y+=w
    if i==3:
        cyl('vaso',(0,1.8,z+0.5),0.45,1.0,M('Terracota','b8643c',0.8),verts=16)
        for a in range(6):
            ang=a*math.pi/3;box('folha',(math.cos(ang)*0.4,1.8+math.sin(ang)*0.4,z+1.5),(0.1,0.5,1.1),M('Folha','3f8a4a',0.8),0.0).rotation_euler=(0,0.5,ang)
join('Estante');export('EstanteLivros')
# ---------- BANCO DE PRACA (ferro fundido + ripas curvas) ----------
reset()
IRON=M('Ferro','2b2f33',0.4,0.8);WD=M('Madeira','b07a46',0.6)
for sy in(-3.7,3.7):
    # pernas em arco: perfil lateral
    prof=[(-1.15,0.0),(-1.0,1.2),(-0.7,2.0),(-0.4,2.1),(1.0,2.1),(1.1,1.2),(1.15,0.0)]
    for a,b in zip(prof,prof[1:]):
        L=math.hypot(b[0]-a[0],b[1]-a[1]);ang=math.atan2(b[1]-a[1],b[0]-a[0])
        o=box('perna',((a[0]+b[0])/2,sy,(a[1]+b[1])/2),(L,0.36,0.3),IRON,0.06);o.rotation_euler=(0,-ang,0)
    # encosto curvo
    enc=[(-0.5,2.1),(-0.85,3.1),(-1.1,4.2),(-1.2,5.0)]
    for a,b in zip(enc,enc[1:]):
        L=math.hypot(b[0]-a[0],b[1]-a[1]);ang=math.atan2(b[1]-a[1],b[0]-a[0])
        o=box('enc',((a[0]+b[0])/2,sy,(a[1]+b[1])/2),(L,0.36,0.3),IRON,0.06);o.rotation_euler=(0,-ang,0)
    # braco com voluta
    box('braco',(0.2,sy,3.45),(2.1,0.36,0.26),IRON,0.06)
    cyl('apoio',(0.95,sy,2.8),0.14,1.4,IRON,verts=12);sph('voluta',(1.25,sy,3.45),0.34,IRON,(1,0.9,1))
    box('pe',(0.0,sy,0.12),(2.6,0.6,0.24),IRON,0.08)
# ripas do assento (levemente curvas)
for i in range(5):box('ripa_assento',(-0.55+i*0.38,0,2.27-0.05*abs(i-1.5)*0.2),(0.34,8.2,0.2),WD,0.06)
for i in range(3):
    z=2.55+i*0.78;x=-0.62-i*0.22
    o=box('ripa_enc',(x,0,z),(0.18,8.0,0.62),WD,0.05);o.rotation_euler=(0,-0.28,0)
box('trav',(0.2,0,0.7),(0.14,7.4,0.14),IRON,0.02)
join('Banco');export('BancoPraca')
