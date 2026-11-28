from PIL import Image, ImageDraw, ImageFont
import numpy as np
src='/workspace/press/figma/p/notif01.png'
im=Image.open(src).convert('RGB'); a=np.array(im).astype(int); d=ImageDraw.Draw(im)
FP='/home/box/.fonts/NotoSansJP-VF.ttf'
def font(sz,w):
    f=ImageFont.truetype(FP,sz)
    try: f.set_variation_by_axes([w])
    except Exception as e: print('var',e)
    return f
ftitle=font(28,700); fbody=font(24,500)
cards=[(677,915),(937,1075),(1097,1261),(1283,1445),(1467,1631),(1653,1815),(1837,1999),(2073,2235),(2257,2419),(2493,2621)]
bands={0:[(755,779),(791,815),(827,847)],1:[(1021,1043)],2:[(1175,1199),(1211,1231)],3:[(1361,1385),(1398,1417)],7:[(2151,2175),(2188,2207)]}
titles=[(706,732),(972,998),(1126,1152),(1312,1338),(1496,1522),(1682,1708),(1866,1892),(2102,2128),(2286,2312),(2522,2548)]
names=['たろう','はなこ','たろう','はなこ','たろう','はなこ','たろう','はなこ','たろう','はなこ']
bodies={0:'性的な表現の可能性のあるメッセージが、たろうさんのLINEで検知されました。まずは出来る限り落ち着いて、たろうさん…',
1:'利用時間のルールが変更されました。',
2:'3件の画像を誤検知として報告しました。',
3:'ゲームアプリでの課金をコドマモが自動的にブロックしました。',
7:'ゲームアプリでの課金をコドマモが自動的にブロックしました。'}
def darkest(box):
    r=a[box[1]:box[3],box[0]:box[2],:]; flat=r.reshape(-1,3); return tuple(int(x) for x in flat[flat.sum(1).argmin()])
def wrap(t,f,wmax):
    lines=[];cur=''
    for ch in t:
        if d.textlength(cur+ch,font=f)>wmax: lines.append(cur);cur=ch
        else: cur+=ch
    lines.append(cur); return lines
for i,(ty0,ty1) in enumerate(titles):
    # title x extent
    reg=a[ty0-2:ty1+2,195:560,:]; xs=np.where((reg.min(axis=2)<150).any(axis=0))[0]
    x0=195+xs.min(); x1=195+xs.max()+3
    col=darkest((x0,ty0,x1,ty1))
    d.rectangle((x0-3,ty0-4,x1+4,ty1+5),fill=(255,255,255))
    d.text((x0,(ty0+ty1)/2+1),names[i],font=ftitle,fill=col,anchor='lm')
for i,t in bodies.items():
    bs=bands[i]; col=darkest((195,bs[0][0],690,bs[0][1]))
    d.rectangle((195,bs[0][0]-6,700,bs[-1][1]+6),fill=(255,255,255))
    lines=wrap(t,fbody,400 if i==2 else 470)
    for j,l in enumerate(lines[:len(bs)]):
        b=bs[j]; d.text((199,(b[0]+b[1])/2+1),l,font=fbody,fill=col,anchor='lm')
# bottom hidden card title
reg=a[2766:2806,195:560,:]; m=(reg.min(axis=2)<150)
ys=np.where(m.any(axis=1))[0]; print('bottom',ys.min() if len(ys) else None, ys.max() if len(ys) else None)

base=im.copy()
arr=np.array(im)
for y in range(2766,2806):
    arr[y,190:420,:]=arr[y,500,:]
im2=Image.fromarray(arr); d2=ImageDraw.Draw(im2)
d2.text((199,2770),'たろう',font=ftitle,fill=(34,34,34),anchor='lm')
arr2=np.array(im2); arr2[:2766]=np.array(base)[:2766]
im=Image.fromarray(arr2)
im.save('notif01_fixed.png'); print('ok')
