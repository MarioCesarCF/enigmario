# Na pasta do jogo: python icons/gerar_icones.py icons
# O tabuleiro da trilha (três quadrados) com um moinho de peças claras na linha de cima.
import sys
from PIL import Image, ImageDraw
out = sys.argv[1]
BG=(27,23,18); MADEIRA=(201,154,91); TRACO=(59,40,20); CLARA=(246,238,223); ESCURA=(43,36,32); BORDA=(122,106,85)

def draw(size, rounded, content):
    S=size*4; im=Image.new('RGBA',(S,S),(0,0,0,0)); d=ImageDraw.Draw(im)  # desenha grande e reduz: bordas suaves
    if rounded: d.rounded_rectangle([0,0,S-1,S-1], radius=int(S*.22), fill=MADEIRA)
    else: d.rectangle([0,0,S,S], fill=MADEIRA)
    a=S*content; o=(S-a)/2; u=a/6; w=max(2,int(u*.12))
    P=lambda x,y:(o+x*u,o+y*u)
    for r in range(3): d.rectangle([*P(r,r),*P(6-r,6-r)], outline=TRACO, width=w)
    for a0,b0 in [((3,0),(3,2)),((3,4),(3,6)),((0,3),(2,3)),((4,3),(6,3))]: d.line([*P(*a0),*P(*b0)], fill=TRACO, width=w)
    R=u*.42
    def peca(x,y,c):
        cx,cy=P(x,y); d.ellipse([cx-R,cy-R,cx+R,cy+R], fill=c, outline=BORDA if c==CLARA else (0,0,0), width=max(1,int(u*.06)))
    for x in (0,3,6): peca(x,0,CLARA)
    for x,y in [(1,1),(5,3),(2,4)]: peca(x,y,ESCURA)
    peca(4,4,CLARA)
    return im.resize((size,size), Image.LANCZOS)

draw(192,True,.80).save(f'{out}/icon-192.png')
draw(512,True,.80).save(f'{out}/icon-512.png')
draw(512,False,.62).save(f'{out}/icon-maskable-512.png')
draw(180,False,.80).convert('RGB').save(f'{out}/apple-touch-icon.png')
draw(64,True,.86).save(f'{out}/favicon-64.png')
