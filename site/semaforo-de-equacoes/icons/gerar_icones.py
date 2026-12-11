# Na pasta do jogo: python icons/gerar_icones.py icons
# Um semáforo com três luzes: vermelha com +, amarela com × e verde com =.
import sys
from PIL import Image, ImageDraw
out = sys.argv[1]
BG=(23,24,28); CAIXA=(45,48,56); LUZES=[(201,42,42),(232,177,15),(47,158,68)]; BRANCO=(255,255,255); TINTA=(42,29,0)

def draw(size, rounded, content):
    S=size*4; im=Image.new('RGBA',(S,S),(0,0,0,0)); d=ImageDraw.Draw(im)  # desenha grande e reduz: bordas suaves
    if rounded: d.rounded_rectangle([0,0,S-1,S-1], radius=int(S*.22), fill=BG)
    else: d.rectangle([0,0,S,S], fill=BG)
    a=S*content; o=(S-a)/2
    w=a*.46; x0=(S-w)/2
    d.rounded_rectangle([x0,o,x0+w,o+a], radius=int(w*.3), fill=CAIXA)
    R=a*.135; cx=S/2; t=R*.22; h=R*.5
    for k,cor in enumerate(LUZES):
        cy=o+a*(.19+.31*k)
        d.ellipse([cx-R,cy-R,cx+R,cy+R], fill=cor)
        tinta = TINTA if k==1 else BRANCO
        if k==0:                                   # +
            d.rectangle([cx-h,cy-t/2,cx+h,cy+t/2], fill=tinta); d.rectangle([cx-t/2,cy-h,cx+t/2,cy+h], fill=tinta)
        elif k==1:                                 # ×
            m=h*.75; d.line([cx-m,cy-m,cx+m,cy+m], fill=tinta, width=int(t)); d.line([cx-m,cy+m,cx+m,cy-m], fill=tinta, width=int(t))
        else:                                      # =
            g=t*.9; d.rectangle([cx-h,cy-g-t,cx+h,cy-g], fill=tinta); d.rectangle([cx-h,cy+g,cx+h,cy+g+t], fill=tinta)
    return im.resize((size,size), Image.LANCZOS)

draw(192,True,.80).save(f'{out}/icon-192.png')
draw(512,True,.80).save(f'{out}/icon-512.png')
draw(512,False,.62).save(f'{out}/icon-maskable-512.png')
draw(180,False,.80).convert('RGB').save(f'{out}/apple-touch-icon.png')
draw(64,True,.90).save(f'{out}/favicon-64.png')
