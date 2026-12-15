import sys;sys.path.insert(0,'.')
from lib import *
def srgb(h):return tuple(((int(h[i:i+2],16)/255)**2.2) for i in(0,2,4))
WOOD=lambda:mat('Madeira',srgb('b98a58'),0.55);DARK=lambda:mat('MadeiraEscura',srgb('6b4a30'),0.6)
METAL=lambda:mat('Metal',srgb('8a8f98'),0.35,0.9);BLUE=lambda:mat('Azul',srgb('3c5c96'),0.5)
WHITE=lambda:mat('Branco',srgb('f1f1f3'),0.5);RED=lambda:mat('Vermelho',srgb('b8443c'),0.5);GREY=lambda:mat('Cinza',srgb('4a4e56'),0.5)
# 1) carteira escolar (Y-up apos export; modelar com Z-up, 1u=1 stud)
reset()
box('tampo',(0,0,3.0),(3.0,4.2,0.3),WOOD(),0.06)
box('borda',(0,0,2.8),(3.1,4.3,0.12),DARK(),0.03)
for y in(-1.8,1.8):
    box('ladoV',(0,y,1.5),(2.5,0.22,3.0),METAL(),0.04)
    box('pe',(0,y,0.1),(2.7,0.4,0.2),METAL(),0.04)
box('travessa',(0,0,1.2),(0.2,3.6,0.2),METAL(),0.03)
box('porta_objetos',(0,0,2.45),(2.4,3.2,0.5),METAL(),0.05)
join('Carteira');export('Carteira')
# 2) cadeira escolar
reset()
box('assento',(0,0,2.2),(2.2,2.2,0.3),BLUE(),0.12,3)
box('encosto',(-1.0,0,3.6),(0.25,2.1,2.0),BLUE(),0.1,3)
for sx in(-0.9,0.9):
    for sy in(-0.9,0.9):cyl('perna',(sx,sy,1.1),0.09,2.2,METAL())
box('trav1',(0,-0.9,1.0),(1.8,0.1,0.1),METAL(),0.01);box('trav2',(0,0.9,1.0),(1.8,0.1,0.1),METAL(),0.01)
join('CadeiraEscolar');export('CadeiraEscolar')
# 3) banco de praca
reset()
for i in range(6):box('ripa_a',(0,-3.5+i*1.4,2.0),(1.2,1.2,0.22),WOOD(),0.05)
for i in range(4):box('ripa_e',(-0.65,-3.5+i*1.4,2.9+i*0.65),(0.22,1.2,1.0),WOOD(),0.05)
for sy in(-3.8,3.8):
    box('lateral',(0,sy,1.0),(2.4,0.35,2.0),METAL(),0.06)
    box('braco',(0,sy,2.8),(2.2,0.35,0.3),METAL(),0.06)
    box('perna_tr',(-1.0,sy,2.2),(0.35,0.35,2.8),METAL(),0.06)
join('BancoPraca');export('BancoPraca')
# 4) leito hospitalar
reset()
box('colchao',(0,0,3.0),(3.4,7.6,0.9),WHITE(),0.25,3)
box('lencol',(0,-0.6,3.5),(3.5,5.0,0.2),mat('Azulclaro',srgb('9cc6e6'),0.7),0.08)
box('travesseiro',(0,3.0,3.75),(2.4,1.6,0.5),WHITE(),0.2,3)
box('estrado',(0,0,2.3),(3.2,7.4,0.4),GREY(),0.05)
box('cab',(0,-4.0,3.6),(3.4,0.3,2.4),WHITE(),0.1);box('pes',(0,4.0,3.2),(3.4,0.3,1.8),WHITE(),0.1)
for sx in(-1.5,1.5):
    box('grade',(sx,0.5,3.8),(0.1,4.4,0.9),METAL(),0.03)
    for sy in(-3.0,3.0):cyl('roda',(sx,sy,0.5),0.45,0.35,GREY(),rot=(0,math.pi/2,0));cyl('haste',(sx,sy,1.4),0.12,1.8,METAL())
join('LeitoHospital');export('LeitoHospital')
