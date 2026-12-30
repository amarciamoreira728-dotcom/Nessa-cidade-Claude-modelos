import sys,math;sys.path.insert(0,'.')
from lib import *
import bpy
def srgb(h):return tuple(((int(h[i:i+2],16)/255)**2.2) for i in(0,2,4))
M=lambda n,h,r=0.55,m=0:mat(n,srgb(h),r,m)
OUT=sys.argv[-1]
# convencao: x direita, y = -profundidade (frente do predio = -Y => Roblox +Z), z = altura
def B(name,x,y,z,w,d,h,m,bev=0.03):  # centro em x,y,z (y de blender); w=x, d=y, h=z
    return box(name,(x,y,z),(w,d,h),m,bev=bev,seg=1)
def text(s,x,y,z,size,m,ext=0.5,rotz=0):
    bpy.ops.object.text_add(location=(x,y,z),rotation=(math.pi/2,0,rotz))
    t=bpy.context.object;t.data.body=s;t.data.size=size;t.data.extrude=ext;t.data.align_x='CENTER';t.data.align_y='CENTER';t.data.space_character=1.05
    bpy.ops.object.convert(target='MESH');t.data.materials.append(m);return t

# =================== FACHADA ===================
def fachada():
    reset()
    PAR=M('Parede','efe6d2',0.8);RED=M('Vermelho','c0302a',0.5);WH=M('Branco','fafafa',0.5);GL=M('Vidro','9fd3e6',0.1)
    DK=M('Moldura','2c2f36',0.5,0.4);ROOF=M('Telhado','3a3d44',0.9);MT=M('Metal','b9bec4',0.4,0.8);CON=M('Calcada','cdc8bc',0.9)
    BASE=M('Rodape','8a8579',0.9);GRN=M('Verde','3c9646',0.6);LET=M('Letreiro','fafafa',0.4)
    W,D,H=110,70,14.5
    B('Piso',0,0,0.15,112,72,0.3,CON,0.02)
    # paredes com aberturas. frente (y=-35): janelas + porta; fundo; laterais
    def wall_front(y,ops,sign=1):
        # ops: (xc,largura,sill,topo) aberturas; monta segmentos acima/abaixo/entre
        xs=sorted(ops,key=lambda o:o[0]);cur=-W/2
        for xc,w,s,t in xs:
            a,b=xc-w/2,xc+w/2
            if a>cur:B('Pano',(cur+a)/2,y,H/2+0.3,a-cur,0.8,H,PAR,0.02)
            if s>0.31:B('Peitoril',xc,y,0.3+(s-0.3)/2,w,0.8,s-0.3,PAR,0.02)
            if t<H+0.3:B('Verga',xc,y,(t+H+0.3)/2,w,0.8,H+0.3-t,PAR,0.02)
            cur=b
        if cur<W/2:B('Pano',(cur+W/2)/2,y,H/2+0.3,W/2-cur,0.8,H,PAR,0.02)
    wins=[-42,-24,24,42]
    ops=[(x,12,2.5,10.5) for x in wins]+[(0,14,0.3,11)]
    wall_front(-35,ops)
    for x in wins:
        yy=-35
        B('Vidro',x,yy,6.5,11.4,0.15,7.6,GL,0)
        for dx in(-6,6):B('Moldura',x+dx,yy-0.25,6.5,0.5,0.5,8.4,DK,0.02)
        B('Moldura',x,yy-0.25,10.7,12.4,0.5,0.5,DK,0.02);B('Moldura',x,yy-0.25,2.4,12.4,0.5,0.5,DK,0.02)
        for k in range(1,3):B('Divisoria',x-6+k*4,yy-0.2,6.5,0.25,0.3,7.8,DK,0.01)
        B('Divisoria',x,yy-0.2,6.5,11.6,0.3,0.25,DK,0.01)
        B('Soleira',x,yy-0.7,2.3,13.4,1.4,0.4,BASE,0.05)
    # porta dupla
    for s in(-1,1):
        B('PortaVidro',s*3.4,-35,5.9,6.2,0.15,10.3,GL,0)
        B('Moldura',s*3.4,-35.25,11,6.6,0.5,0.5,DK,0.02);B('Moldura',s*6.55,-35.25,5.9,0.5,0.5,10.8,DK,0.02);B('Moldura',s*0.25,-35.25,5.9,0.5,0.5,10.8,DK,0.02)
        B('Puxador',s*1.2,-35.7,5.5,0.3,0.3,3.4,MT,0.05)
    B('Moldura',0,-35.25,0.6,13.5,0.5,0.6,DK,0.02)
    # fundo, laterais
    B('ParedeFundo',0,35,H/2+0.3,W,0.8,H,PAR,0.02)
    for sx in(-1,1):
        wall=B('ParedeLado',sx*55,0,H/2+0.3,0.8,D,H,PAR,0.02)
        for yy in(-15,15):
            B('JanelaAlta',sx*55.3,yy,9.5,0.15,10,3,GL,0);B('Moldura',sx*55.45,yy,9.5,0.3,10.6,3.6,DK,0.02)
    # rodape e pilastras
    for sx in(-1,1):B('Rodape',sx*55.2,0,0.9,1.2,D+1,1.2,BASE,0.03)
    B('Rodape',0,-35.2,0.9,W+2,1.2,1.2,BASE,0.03);B('Rodape',0,35.2,0.9,W+2,1.2,1.2,BASE,0.03)
    for x in(-54,-33,-12.5,12.5,33,54):B('Pilastra',x,-35.5,H/2+0.3,1.6,1.2,H,WH,0.04)
    # faixas e cornija
    B('FaixaVermelha',0,-35.6,12.6,W+1,0.6,3.4,RED,0.03)
    B('FaixaBranca',0,-35.7,10.6,W+1.5,0.6,0.7,WH,0.03)
    B('Cornija',0,-35.4,14.9,W+3,1.6,0.8,WH,0.04)
    for sx in(-1,1):B('CornijaLado',sx*55.4,0,14.9,1.6,D+3,0.8,WH,0.04)
    B('CornijaFundo',0,35.4,14.9,W+3,1.6,0.8,WH,0.04)
    # telhado/platibanda
    B('Laje',0,0,15.2,W+1,D+1,0.8,ROOF,0.03)
    for sx in(-1,1):B('Platibanda',sx*55.5,0,16.8,0.9,D+1,2.4,PAR,0.03)
    for sy in(-1,1):B('Platibanda',0,sy*35.5,16.8,W+1,0.9,2.4,PAR,0.03)
    # letreiro 3D + painel
    B('PainelLetreiro',0,-36.1,16.9,58,0.6,4.2,RED,0.05)
    B('MolduraPainel',0,-36.0,16.9,59.4,0.4,5.0,WH,0.05)
    text('MERCADO CENTRAL',0,-36.8,16.9,3.0,LET,0.3)
    # lateral
    B('PainelLateral',55.9,0,16.9,0.6,36,4.0,GRN,0.05);
    text('SUPERMERCADO',56.5,0,16.9,2.6,LET,0.3,rotz=-math.pi/2)
    # marquise
    for dx in(-14.5,14.5):
        for dy in(-41,-45):B('ColunaMarquise',dx,dy,5.8,0.9,0.9,11.6,WH,0.05)
    B('Marquise',0,-42,11.8,35,10,0.7,RED,0.06);B('MarquiseTopo',0,-42,12.35,35.6,10.6,0.4,WH,0.04)
    B('MarquiseFaixa',0,-47.2,11.5,35.6,0.4,1.2,WH,0.03)
    # calcada de entrada e degrau
    B('CalcadaEntrada',0,-41,0.45,114,12,0.3,CON,0.02)
    B('Degrau',0,-36.6,0.45,16,1.6,0.4,BASE,0.04)
    # ar condicionado e exaustores
    for i in range(-2,3):
        B('ArCond',i*16,12,17.7,8,6,2.4,MT,0.05)
        cyl('Ventilador',(i*16,12,19.0),2.2,0.3,DK,verts=20)
    # caixa dagua
    cyl('CaixaDagua',(40,25,19.5),3.5,5,MT,verts=24);cyl('TampaCaixa',(40,25,22.2),3.6,0.4,DK,verts=24)
    for dx in(-2,2):
        for dy in(-2,2):B('PeCaixa',40+dx,25+dy,17.3,0.4,0.4,1.8,DK,0.01)
    # doca traseira
    B('Doca',34,36.5,0.9,16,3,1.6,BASE,0.04);B('PortaDoca',34,35.5,6,12,0.3,10,MT,0.03)
    for k in range(10):B('RipaDoca',34,35.45,1.5+k,12,0.1,0.15,DK,0.01)
    B('LuminosoDoca',34,35.5,12,3,0.3,0.8,GRN,0.03)
    join('MercadoFachada');export('MercadoFachada',OUT)

# =================== GONDOLA ===================
PROD=[('ProdVermelho','d6402f'),('ProdAmarelo','efbf35'),('ProdAzul','3f8fd0'),('ProdVerde','4fa650'),('ProdLaranja','e8822f'),('ProdRoxo','8a55a8')]
def gondola():
    reset()
    MT=M('Metal','b9bec4',0.4,0.8);BODY=M('Corpo','dde0e4',0.5,0.3);RED=M('Vermelho','c0302a',0.5);DK=M('Escuro','2c2f36',0.5)
    pm=[M(n,h,0.5) for n,h in PROD];LB=M('Etiqueta','fafafa',0.4)
    L,Dp=12,3.2
    B('Base',0,0,0.7,L,Dp,1.4,DK,0.04)
    B('Fundo',0,0,5.2,L,0.4,8,BODY,0.04)
    for sx in(-1,1):B('Lateral',sx*(L/2-0.1),0,4.4,0.3,Dp,7.6,BODY,0.04)
    for lv in range(4):
        zb=1.8+lv*1.9
        B('Prateleira',0,0,zb,L-0.3,Dp-0.1,0.2,MT,0.02)
        B('Etiqueta',0,-Dp/2+0.05,zb+0.2,L-0.4,0.05,0.35,LB,0)
        for side in(-1,1):
            for b in range(8):
                c=pm[(b+lv+(side>0))%6]
                h=0.9+((b*3+lv)%3)*0.25
                B('Prod',-5.2+b*1.45,side*0.85,zb+0.1+h/2,1.15,0.95,h,c,0.06)
    B('Topo',0,0,9.3,L-0.2,Dp-0.4,0.3,BODY,0.04)
    B('PlacaCorredor',0,0,10.5,8,0.25,1.6,RED,0.05)
    for sx in(-1,1):B('Haste',sx*3,0,9.9,0.2,0.2,1.2,DK,0.01)
    join('MercadoGondola');export('MercadoGondola',OUT)
# =================== CAIXA ===================
def caixa():
    reset()
    BODY=M('Balcao','3c4049',0.5);TOP=M('Granito','ebebee',0.3);BELT=M('Esteira','1d1e22',0.9);DK=M('Escuro','2c2f36',0.5);MT=M('Metal','b9bec4',0.4,0.8)
    GR=M('LuzVerde','4cd964',0.3);SC=M('Tela','101216',0.1);RED=M('Vermelho','c0302a',0.5)
    B('Corpo',0,0,1.7,7,2.6,3.4,BODY,0.06);B('Tampo',0,0,3.5,7.4,2.9,0.25,TOP,0.04)
    B('Esteira',-0.6,0,3.75,5.2,1.8,0.25,BELT,0.04)
    for k in range(5):B('RoloEsteira',-2.8+k*1.1,0,3.9,0.12,1.8,0.12,MT,0.01)
    B('Caixa',2.8,0.2,4.5,1.7,1.5,1.6,DK,0.08);B('Tela',2.8,-0.55,5.0,1.4,0.1,0.9,SC,0.01)
    B('Gaveta',2.8,-0.9,3.85,1.5,0.3,0.15,MT,0.01)
    B('Scanner',1.4,0.7,3.8,1.0,0.6,0.1,SC,0.01)
    B('Cesta',-3.6,0,0.6,0.1,0.1,0.1,DK,0)
    B('PosteLuz',3.4,1.1,7,0.25,0.25,6,DK,0.02);B('Luminoso',3.4,0.3,10.0,3,0.4,1.5,GR,0.05);B('PlacaCaixa',3.4,0.3,10.0,2.2,0.45,1.0,DK,0.02)
    B('Divisoria',0,1.5,2.0,7,0.15,3.6,TOP,0.02)
    join('MercadoCaixa');export('MercadoCaixa',OUT)
# =================== FREEZER ===================
def freezer():
    reset()
    BODY=M('Corpo','e4e8ec',0.4,0.3);GL=M('Vidro','a9dcec',0.1);DK=M('Escuro','2c2f36',0.5);MT=M('Metal','b9bec4',0.4,0.8);LG=M('Luz','f4fbff',0.3)
    pm=[M(n,h,0.5) for n,h in PROD]
    L,Dp,H=9,3,9
    B('Base',0,0,0.5,L,Dp,1,DK,0.04);B('Fundo',Dp/2-0.2,0,H/2,0.4,L,H,BODY,0.04) if False else None
    B('Costas',0,Dp/2-0.2,H/2,L,0.4,H,BODY,0.04)
    for sx in(-1,1):B('Lateral',sx*(L/2-0.15),0,H/2,0.3,Dp,H,BODY,0.04)
    B('Topo',0,0,H+0.15,L,Dp,0.3,BODY,0.04);B('Letreiro',0,-Dp/2+0.1,H-0.4,L-0.6,0.2,0.8,DK,0.03)
    for lv in range(4):
        zb=1.4+lv*1.9;B('Prateleira',0,0.2,zb,L-0.6,Dp-0.6,0.15,MT,0.02)
        for b in range(7):
            B('Prod',-3.6+b*1.2,0.3,zb+0.65,0.95,1.2,1.1,pm[(b+lv)%6],0.08)
    for k in range(3):
        x=-3+k*3;B('PortaVidro',x,-Dp/2+0.05,4.7,2.9,0.1,7.4,GL,0)
        B('Moldura',x,-Dp/2,8.5,3.0,0.2,0.2,DK,0.01);B('Moldura',x,-Dp/2,0.95,3.0,0.2,0.2,DK,0.01)
        B('Puxador',x+1.2,-Dp/2-0.25,4.7,0.15,0.15,3,MT,0.04)
    B('LuzInterna',0,0.4,9.0,L-1,0.3,0.15,LG,0.01)
    join('MercadoFreezer');export('MercadoFreezer',OUT)
# =================== HORTIFRUTI ===================
def hortifruti():
    reset()
    WD=M('Madeira','9b6b3f',0.85);WD2=M('MadeiraEscura','6b4526',0.85);GRN=M('Verde','3c9646',0.6);DK=M('Escuro','2c2f36',0.5)
    fr=[M('FrutaVermelha','d12f26',0.4),M('FrutaAmarela','f0c230',0.4),M('FrutaVerde','6fb83c',0.4),M('FrutaLaranja','ee8a2c',0.4),M('FrutaRoxa','7c3f98',0.4)]
    L,Dp=12,5
    B('Estrutura',0,0,1.4,L,Dp,2.8,WD2,0.05)
    for sx in(-1,1):B('Pe',sx*5.6,0,0.7,0.5,Dp-0.3,1.4,DK,0.02)
    for k in range(4):
        cx=-4.5+k*3.0
        B('Caixote',cx,0,3.1,2.8,Dp-0.5,0.7,WD,0.04)
        for r in range(3):
            for c in range(3):
                bpy.ops.mesh.primitive_uv_sphere_add(radius=0.5,location=(cx-0.9+c*0.9,-1.2+r*1.1,3.9),segments=10,ring_count=6)
                o=bpy.context.object;o.data.materials.append(fr[(k+r+c)%5]);bpy.ops.object.shade_smooth()
    B('Inclinada',0,1.8,3.6,L,0.3,1.6,WD,0.03)
    B('Placa',0,2.2,6.2,6,0.2,1.4,GRN,0.04);B('Haste',-2.7,2.2,4.8,0.15,0.15,2,DK,0.01);B('Haste',2.7,2.2,4.8,0.15,0.15,2,DK,0.01)
    join('MercadoHortifruti');export('MercadoHortifruti',OUT)
# =================== BALCAO (acougue/padaria) ===================
def balcao():
    reset()
    BODY=M('Balcao','e9ebee',0.4);TOP=M('Granito','4a4d55',0.3);GL=M('Vidro','b3e0ee',0.1);RED=M('Carne','b8393b',0.5);PINK=M('Carne2','e58b92',0.5)
    PAO=M('Pao','d8a24f',0.6);PAO2=M('Pao2','a86a2f',0.6);DK=M('Escuro','2c2f36',0.5);MT=M('Metal','b9bec4',0.4,0.8)
    L,Dp=24,4
    B('Corpo',0,0,1.7,L,Dp,3.4,BODY,0.06);B('Tampo',0,-0.3,3.5,L+0.2,Dp+0.6,0.2,TOP,0.03)
    B('Rodape',0,-Dp/2,0.2,L,0.2,0.4,DK,0.02)
    # vitrine curva simplificada
    B('VidroFrente',0,-1.6,4.9,L-0.4,0.12,2.2,GL,0);B('VidroTopo',0,-0.5,6.0,L-0.4,2.4,0.12,GL,0)
    for sx in range(5):B('MolduraV',-L/2+0.2+sx*(L-0.4)/4,-1.6,4.9,0.2,0.2,2.4,MT,0.01)
    for k in range(8):
        x=-10.4+k*3
        B('Peca',x,-0.4,3.85,2.4,1.6,0.5,RED if k%2==0 else PINK,0.18)
        B('Peca2',x+0.3,0.5,3.85,2,1.0,0.4,PINK if k%2==0 else RED,0.15)
    B('Fundo',0,1.7,5.5,L,0.3,4,BODY,0.04)
    join('MercadoBalcao');export('MercadoBalcao',OUT)
def balcaoPadaria():
    reset()
    BODY=M('Balcao','b88a56',0.7);TOP=M('Granito','4a4d55',0.3);GL=M('Vidro','b3e0ee',0.1);PAO=M('Pao','d8a24f',0.6);PAO2=M('Pao2','a86a2f',0.6);DK=M('Escuro','2c2f36',0.5);MT=M('Metal','b9bec4',0.4,0.8)
    L,Dp=24,4
    B('Corpo',0,0,1.7,L,Dp,3.4,BODY,0.06);B('Tampo',0,-0.3,3.5,L+0.2,Dp+0.6,0.2,TOP,0.03)
    B('Rodape',0,-Dp/2,0.2,L,0.2,0.4,DK,0.02)
    B('VidroFrente',0,-1.6,4.9,L-0.4,0.12,2.2,GL,0);B('VidroTopo',0,-0.5,6.0,L-0.4,2.4,0.12,GL,0)
    for sx in range(5):B('MolduraV',-L/2+0.2+sx*(L-0.4)/4,-1.6,4.9,0.2,0.2,2.4,MT,0.01)
    for k in range(10):
        x=-10.8+k*2.4
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.8,location=(x,-0.3,3.95),segments=12,ring_count=8);o=bpy.context.object;o.scale=(1.3,0.8,0.6)
        bpy.ops.object.transform_apply(scale=True);o.data.materials.append(PAO if k%2 else PAO2);bpy.ops.object.shade_smooth()
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.7,location=(x+0.2,0.9,3.9),segments=12,ring_count=8);o=bpy.context.object;o.scale=(1.2,0.8,0.55)
        bpy.ops.object.transform_apply(scale=True);o.data.materials.append(PAO2 if k%2 else PAO);bpy.ops.object.shade_smooth()
    B('Fundo',0,1.7,5.5,L,0.3,4,BODY,0.04)
    join('MercadoBalcaoPadaria');export('MercadoBalcaoPadaria',OUT)
# =================== CARRINHO ===================
def carrinho():
    reset()
    MT=M('Metal','b9bec4',0.4,0.8);RED=M('Vermelho','c0302a',0.5);DK=M('Escuro','2c2f36',0.6)
    for sx in(-1,1):
        for sy in(-1,1):cyl('Roda',(sx*0.7,sy*1.2,0.3),0.3,0.2,DK,rot=(0,math.pi/2,0),verts=12)
    B('Chassi',0,0,0.7,1.7,3,0.15,MT,0.02)
    for sx in(-1,1):
        B('LadoCesta',sx*0.95,0,1.7,0.08,3,1.6,MT,0.01)
    B('FrenteCesta',0,-1.5,1.7,1.9,0.08,1.6,MT,0.01);B('Fundo',0,0,1.0,1.9,3,0.08,MT,0.01)
    B('Alca',0,1.5,2.9,1.9,0.12,0.12,RED,0.03);B('AlcaPoste',0.9,1.4,2.5,0.12,0.12,1,RED,0.03);B('AlcaPoste',-0.9,1.4,2.5,0.12,0.12,1,RED,0.03)
    join('MercadoCarrinho');export('MercadoCarrinho',OUT)
for f in(fachada,gondola,caixa,freezer,hortifruti,balcao,balcaoPadaria,carrinho):f()
