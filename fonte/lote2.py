import sys,random;sys.path.insert(0,'.')
from lib import *
def srgb(h):return tuple(((int(h[i:i+2],16)/255)**2.2) for i in(0,2,4))
M=lambda n,h,r=0.55,m=0:mat(n,srgb(h),r,m)
WOOD=lambda:M('Madeira','b98a58');DARK=lambda:M('MadeiraEscura','6b4a30',0.6);METAL=lambda:M('Metal','8a8f98',0.35,0.9)
BLUE=lambda:M('Azul','3c5c96');WHITE=lambda:M('Branco','f1f1f3');RED=lambda:M('Vermelho','b8443c');GREY=lambda:M('Cinza','4a4e56');GREEN=lambda:M('Folha','3f8a4a',0.8);BARK=lambda:M('Tronco','6a4a32',0.9)
# mesa do professor
reset()
box('tampo',(0,0,3.4),(3.8,8.0,0.35),DARK(),0.07);box('tampo2',(0,0,3.15),(3.6,7.8,0.2),WOOD(),0.04)
for sy in(-3.6,3.6):box('painel',(0,sy,1.6),(3.4,0.3,3.0),WOOD(),0.05)
box('fundo',(-1.5,0,1.9),(0.2,7.0,2.4),WOOD(),0.03)
for i in range(3):
    box('gaveta',(1.75,2.0,2.6-i*0.85),(0.1,2.6,0.7),DARK(),0.04);cyl('macaneta',(1.85,2.0,2.6-i*0.85),0.1,0.15,METAL(),rot=(0,math.pi/2,0))
join('MesaProfessor');export('MesaProfessor')
# armario de corredor (locker) com 3 portas
reset()
box('corpo',(0,0,4.0),(1.6,3.2,8.0),BLUE(),0.05)
for i in range(3):
    box('porta',(0.85,-1.0+i*1.0,4.0),(0.08,0.9,7.6),M('AzulPorta','4a72b8'),0.03)
    for k in range(5):box('fenda',(0.92,-1.0+i*1.0,6.6+k*0.25),(0.04,0.5,0.06),GREY(),0.0)
    cyl('macaneta',(0.95,-1.0+i*1.0+0.3,4.2),0.07,0.25,METAL(),rot=(0,math.pi/2,0))
box('topo',(0,0,8.05),(1.7,3.3,0.12),GREY(),0.03);box('base',(0,0,0.2),(1.7,3.3,0.4),GREY(),0.03)
join('ArmarioCorredor');export('ArmarioCorredor')
# arvore de rua (copa irregular)
reset();random.seed(4)
cyl('tronco',(0,0,3.5),0.9,7.0,BARK(),verts=12,bev=0)
for a,(dx,dy,dz,r) in enumerate([(0,0,10,4.2),(2.6,1,9,3.2),(-2.6,-1,9.5,3.4),(0.8,-2.6,8.8,3.0),(-1,2.4,11.2,3.2),(1.6,1.8,12,2.6),(-2,0.6,12.4,2.5)]):
    sph('copa',(dx,dy,dz),r,GREEN(),scale=(1,1,0.85))
for a in range(3):
    cyl('galho',(0.6*(a-1),0.5*(a-1),6.8),0.25,2.6,BARK(),rot=(0.5*(a-1),0.5-0.3*a,0),verts=8,bev=0)
join('ArvoreRua');export('ArvoreRua')
# lixeira de rua
reset()
cyl('corpo',(0,0,2.0),1.05,4.0,GREEN(),verts=20,bev=0.05)
cyl('aro',(0,0,4.05),1.12,0.2,METAL(),verts=20,bev=0.03);cyl('abertura',(0,0,3.9),0.8,0.1,GREY(),verts=20,bev=0)
cyl('base',(0,0,0.15),1.1,0.3,GREY(),verts=20,bev=0.03)
for i in range(6):
    a=i*math.pi/3;box('ripa',(math.cos(a)*1.06,math.sin(a)*1.06,2.0),(0.1,0.18,3.4),M('Verde2','2f6a38'),0.01).rotation_euler=(0,0,a)
join('Lixeira');export('Lixeira')
# estante de livros
reset();random.seed(9)
box('corpo',(0,0,4.5),(1.8,6.0,9.0),WOOD(),0.04)
for i in range(5):box('prateleira',(0.2,0,0.4+i*1.9),(1.6,5.6,0.2),DARK(),0.02)
for i in range(4):
    y=-2.6
    while y<2.5:
        w=random.uniform(0.25,0.5);h=random.uniform(1.0,1.6)
        c=random.choice(['b8443c','3c5c96','3f8a4a','d6a83c','7a4a8a','e8e0d0'])
        box('livro',(0.2,y+w/2,0.5+i*1.9+h/2+0.1),(1.1,w*0.95,h),M('L'+c,c,0.7),0.0);y+=w
join('EstanteLivros');export('EstanteLivros')
# mesa de refeitorio com bancos
reset()
box('tampo',(0,0,3.1),(3.2,12.0,0.3),M('Laminado','e6c896',0.5),0.06)
for sy in(-5.2,5.2):box('perna',(0,sy,1.5),(2.8,0.3,3.0),METAL(),0.04)
for sx in(-2.5,2.5):
    box('banco',(sx,0,1.9),(1.2,11.4,0.25),M('Laranja','d2603c'),0.06)
    for sy in(-5.0,5.0):box('pebanco',(sx,sy,0.95),(1.0,0.2,1.9),METAL(),0.03)
join('MesaRefeitorio');export('MesaRefeitorio')
# balcao de recepcao curvo-reto com tampo
reset()
box('base',(0,0,2.2),(3.0,14.0,4.4),WHITE(),0.1)
box('frente',(1.55,0,2.2),(0.1,13.0,3.4),M('AzulMed','2f78b8'),0.05)
box('tampo',(-0.2,0,4.55),(4.0,14.4,0.3),M('Granito','2a2d33',0.25),0.06)
box('tampo_alto',(-1.0,0,5.4),(1.4,14.0,0.2),M('Vidro','a6d4ec',0.1),0.03)
box('soleira',(1.6,0,0.2),(3.4,14.4,0.4),GREY(),0.05)
join('BalcaoRecepcao');export('BalcaoRecepcao')
