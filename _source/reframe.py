from PIL import Image, ImageDraw
import numpy as np, glob, os
SW,SH,B,R,r=1170,2532,27,140,105
def rr(size,rad,k=4):
    m=Image.new('L',(size[0]*k,size[1]*k),0)
    ImageDraw.Draw(m).rounded_rectangle((0,0,size[0]*k-1,size[1]*k-1),radius=rad*k,fill=255)
    return m.resize(size,Image.LANCZOS)
def fillrows(im):
    a=np.array(im.convert('RGBA'))
    al=a[:,:,3]
    for y in range(a.shape[0]):
        xs=np.where(al[y]>200)[0]
        if len(xs)==0: continue
        a[y,:xs.min(),:3]=a[y,xs.min(),:3]; a[y,xs.max()+1:,:3]=a[y,xs.max(),:3]
    # fully transparent rows (none expected)
    a[:,:,3]=255
    return Image.fromarray(a).convert('RGB')
def build(src,dst):
    im=fillrows(Image.open(src))
    s=SW/im.width; im=im.resize((SW,round(im.height*s)),Image.LANCZOS)
    if im.height>=SH: scr=im.crop((0,0,SW,SH))
    else:
        scr=Image.new('RGB',(SW,SH)); scr.paste(im,(0,0))
        last=np.array(im)[-1,:,:]; arr=np.array(scr); arr[im.height:,:,:]=last[None,:,:]; scr=Image.fromarray(arr)
    W,H=SW+2*B,SH+2*B
    fr=Image.new('RGBA',(W,H),(0,0,0,0)); body=Image.new('RGBA',(W,H),(43,46,51,255)); body.putalpha(rr((W,H),R)); fr.alpha_composite(body)
    sc=scr.convert('RGBA'); sc.putalpha(rr((SW,SH),r)); fr.alpha_composite(sc,(B,B))
    fr.save(dst,optimize=True)
for f in sorted(glob.glob('img/frameless/*_frameless.png')):
    k=os.path.basename(f)[:-len('_frameless.png')]
    dst=f'img/framed/{k}_framed.png'
    if os.path.exists(dst): build(f,dst); print(k)
