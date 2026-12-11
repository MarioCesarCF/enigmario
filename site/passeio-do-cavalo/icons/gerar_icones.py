# Na pasta do jogo: python icons/gerar_icones.py icons
import sys
from PIL import Image, ImageDraw
out = sys.argv[1]
BG=(20,35,31); CLARA=(236,220,184); ESCURA=(189,138,88); TINTA=(28,20,8); MARFIM=(255,250,240)

# mesmo desenho do KNIGHT em index.html (caixa de 64)
CURVAS=[((1,-15),(0,-26),(-6,-34)), ((-4,-6),(-10,-9),(-16,-10)), (-3,-7), (-5,7), ((-3,4),(-5,9),(-9,16)), ((-2,4),(-4,7),(-3,10)),
        ((1,4),(5,5),(8,3)), (4,-3), ((3,0),(6,-1),(9,-3)), ((-1,8),(-12,10),(-12,21))]
def cavalo():
    p=[(17,57),(50,57)]
    for seg in CURVAS:
        x,y=p[-1]
        if isinstance(seg[0], int): p.append((x+seg[0],y+seg[1])); continue
        a,b,c=seg
        for i in range(1,25):
            t=i/24; u=1-t
            p.append(tuple(o+3*u*u*t*a[k]+3*u*t*t*b[k]+t**3*c[k] for k,o in enumerate((x,y))))
    return p

def draw(size, rounded, content):
    S=size*4; im=Image.new('RGBA',(S,S),(0,0,0,0)); d=ImageDraw.Draw(im)  # desenha grande e reduz: bordas suaves
    if rounded: d.rounded_rectangle([0,0,S-1,S-1], radius=int(S*.22), fill=BG)
    else: d.rectangle([0,0,S,S], fill=BG)
    a=S*content; o=(S-a)/2; c=a/3
    for r in range(3):
        for k in range(3):
            d.rectangle([o+k*c,o+r*c,o+k*c+c,o+r*c+c], fill=ESCURA if (r+k)%2 else CLARA)
    e=a*.94/64; ox=(S-64*e)/2; oy=o+a*.02
    pts=[(ox+x*e,oy+y*e) for x,y in cavalo()]
    d.polygon(pts, fill=MARFIM); w=int(3.4*e); d.line(pts+pts[:2], fill=TINTA, width=w, joint='curve')
    for x,y in pts: d.ellipse([x-w/2,y-w/2,x+w/2,y+w/2], fill=TINTA)
    R=2.6*e; x,y=ox+23*e,oy+23*e; d.ellipse([x-R,y-R,x+R,y+R], fill=TINTA)
    return im.resize((size,size), Image.LANCZOS)

draw(192,True,.76).save(f'{out}/icon-192.png')
draw(512,True,.76).save(f'{out}/icon-512.png')
draw(512,False,.60).save(f'{out}/icon-maskable-512.png')
draw(180,False,.76).convert('RGB').save(f'{out}/apple-touch-icon.png')
draw(64,True,.84).save(f'{out}/favicon-64.png')
