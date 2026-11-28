from PIL import Image, ImageDraw, ImageFont
import numpy as np
FP='/home/box/.fonts/NotoSansJP-VF.ttf'
def font(sz,w):
    f=ImageFont.truetype(FP,sz); f.set_variation_by_axes([w]); return f
def xext(a,y0,y1,xa=60,xb=700):
    r=a[y0:y1,xa:xb,:]; xs=np.where((r.min(axis=2)<150).any(axis=0))[0]; return xa+xs.min(),xa+xs.max()
def calib(a,band,text,w=500):
    x0,x1=xext(a,*band); target=x1-x0
    best=min(range(18,34),key=lambda s:abs(ImageDraw.Draw(Image.new('RGB',(10,10))).textlength(text,font=font(s,w))-target))
    return best,target
if __name__=='__main__':
    a=np.array(Image.open('/workspace/press/figma/p/modal01.png').convert('RGB')).astype(int)
    print(calib(a,(489,509),'そして、何か少しでも不安がある場合は、右下のボタンか'))
    print(calib(a,(525,545),'ら私たちにチャットを送るか、都道府県警察の少年相談窓'))
    for w in (400,500,600): print(w,calib(a,(489,509),'そして、何か少しでも不安がある場合は、右下のボタンか',w))
