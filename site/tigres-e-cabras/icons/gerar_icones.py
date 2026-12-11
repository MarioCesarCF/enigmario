# Na pasta do jogo: python icons/gerar_icones.py icons
# Pedaço do tabuleiro (3×3 pontos com as diagonais) com um tigre no centro e cabras em volta.
import sys
from PIL import Image, ImageDraw
out = sys.argv[1]
PALHA=(220,198,143); TRACO=(74,58,28); TIGRE=(240,140,0); LISTRA=(43,22,0); CABRA=(244,236,218); CINZA=(107,98,80)

def draw(size, rounded, content):
    S=size*4; im=Image.new('RGBA',(S,S),(0,0,0,0)); d=ImageDraw.Draw(im)  # desenha grande e reduz: bordas suaves
    if rounded: d.rounded_rectangle([0,0,S-1,S-1], radius=int(S*.22), fill=PALHA)
    else: d.rectangle([0,0,S,S], fill=PALHA)
    a=S*content; o=(S-a)/2; u=a/2; w=max(2,int(u*.06))
    P=lambda x,y:(o+x*u,o+y*u)
    for k in range(3):
        d.line([*P(0,k),*P(2,k)], fill=TRACO, width=w); d.line([*P(k,0),*P(k,2)], fill=TRACO, width=w)
    d.line([*P(0,0),*P(2,2)], fill=TRACO, width=w); d.line([*P(2,0),*P(0,2)], fill=TRACO, width=w)
    def cabra(x,y):
        cx,cy=P(x,y); r=u*.24
        d.ellipse([cx-r,cy-r,cx+r,cy+r], fill=CABRA, outline=CINZA, width=max(1,int(u*.03)))
        d.arc([cx-r*1.3,cy-r*1.25,cx-r*.1,cy+r*.1], 200, 300, fill=CINZA, width=max(1,int(u*.04)))
        d.arc([cx+r*.1,cy-r*1.25,cx+r*1.3,cy+r*.1], 240, 340, fill=CINZA, width=max(1,int(u*.04)))
    for x,y in [(0,0),(2,0),(0,2),(2,2),(1,2)]: cabra(x,y)
    cx,cy=P(1,1); r=u*.42
    d.ellipse([cx-r,cy-r,cx+r,cy+r], fill=TIGRE, outline=(92,51,0), width=max(1,int(u*.04)))
    lw=max(2,int(u*.07))
    for sx in (-1,1):
        d.line([cx+sx*r*.75,cy-r*.35,cx+sx*r*.3,cy-r*.3], fill=LISTRA, width=lw)
        d.line([cx+sx*r*.8,cy+r*.2,cx+sx*r*.35,cy+r*.35], fill=LISTRA, width=lw)
    d.line([cx,cy-r*.95,cx,cy-r*.55], fill=LISTRA, width=lw)
    return im.resize((size,size), Image.LANCZOS)

draw(192,True,.70).save(f'{out}/icon-192.png')
draw(512,True,.70).save(f'{out}/icon-512.png')
draw(512,False,.56).save(f'{out}/icon-maskable-512.png')
draw(180,False,.70).convert('RGB').save(f'{out}/apple-touch-icon.png')
draw(64,True,.74).save(f'{out}/favicon-64.png')
