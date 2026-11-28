from PIL import Image, ImageDraw
import numpy as np
from modal import font
f22=font(22,500); col=(58,58,58)
def wrap(d,t,wmax):
    L=[];c=''
    for ch in t:
        if d.textlength(c+ch,font=f22)>wmax: L.append(c);c=ch
        else:c+=ch
    L.append(c);return L
def para(im,d,text,bands,ya,yb,x0=71,wmax=585):
    d.rectangle((62,ya,700,yb),fill=(255,255,255))
    for l,b in zip(wrap(d,text,wmax),bands):
        d.text((x0,(b[0]+b[1])/2+1),l,font=f22,fill=col,anchor='lm')
# modal01
im=Image.open('/workspace/press/figma/p/modal01.png').convert('RGB'); d=ImageDraw.Draw(im)
para(im,d,'たろうさんのLINEで、Masaお金配りますからの性的な表現に関する不審なメッセージを検知しました。お子様のアプリを開いて確認してください。',[(362,385),(397,421),(433,453)],352,462)
para(im,d,'そして、何か少しでも不安がある場合は、右下のボタンから私たちにチャットを送るか、都道府県警察の少年相談窓口にご相談ください。私たちは必ずたろうさんの味方となります。',[(489,509),(525,545),(561,583),(597,617)],481,626)
im.save('modal01_fixed.png')
im=Image.open('/workspace/press/figma/p/modal02.png').convert('RGB'); d=ImageDraw.Draw(im)
para(im,d,'たろうさんのLINEで、不審なメッセージを検知しました。',[(361,385),(397,421)],353,427,wmax=440)
im.save('modal02_fixed.png')
