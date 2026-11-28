from PIL import Image, ImageDraw, ImageFilter
import numpy as np
SRC='/workspace/press/site/img/frameless/selfie_1_camera_frameless.png'
orig=Image.open(SRC).convert('RGBA')
im=orig.copy(); a=np.array(im).astype(int)
Y0,Y1=230,1475
S=4
def layer():
    return Image.new('RGBA',(im.width*S,im.height*S),(0,0,0,0))
def paste(over):
    global im
    o=over.resize(im.size,Image.LANCZOS); im=Image.alpha_composite(im,o)
# --- garment mask (lavender) below y 940
rgb=a[:,:,:3]
lav=(rgb[:,:,2]>215)&(rgb[:,:,0]>165)&(rgb[:,:,0]<215)&(rgb[:,:,1]>150)&(rgb[:,:,1]<205)
rows=np.arange(im.height)[:,None]
M=lav&(rows>930)&(rows<Y1)
ys,xs=np.where(M); print('garment bbox',xs.min(),xs.max(),ys.min(),ys.max())
skin=(abs(rgb[:,:,0]-246)<6)&(abs(rgb[:,:,1]-212)<8)&(abs(rgb[:,:,2]-188)<10)
# neckline trim line colour region (darker purple band) also part of garment
trim=(rgb[:,:,0]>130)&(rgb[:,:,0]<175)&(rgb[:,:,2]>200)&(rows>930)&(rows<1000)
G=M|trim
Gimg=Image.fromarray((G*255).astype('uint8'))
# --- stripes over garment
st=layer(); d=ImageDraw.Draw(st)
y=1030
while y<Y1:
    d.rectangle((0,y*S,im.width*S,(y+20)*S),fill=(255,252,250,255)); y+=84
mask4=Gimg.resize((im.width*S,im.height*S),Image.NEAREST)
st2=Image.new('RGBA',st.size,(0,0,0,0)); st2.paste(st,(0,0),mask4)
paste(st2)
# --- thick trim at neckline (deeper violet)
ys2,xs2=np.where(G&(rows<1000)); 
xl,xr=xs.min(),xs.max()
xl,xr=xs.min(),xs.max()
topy={}
for x in range(xl,xr+1):
    col=np.where(G[900:1100,x])[0]
    if len(col): topy[x]=900+col.min()
tr=layer(); d=ImageDraw.Draw(tr)
xsr=np.array(sorted(topy)); ysr=np.array([topy[x] for x in xsr])
sel=(xsr>xl+30)&(xsr<xr-30)
co=np.polyfit(xsr[sel],ysr[sel],2)
cur=[(x,float(np.polyval(co,x))) for x in range(xl+20,xr-36)]
poly=[(x*S,(y-1)*S) for x,y in cur]+[(x*S,(y+17)*S) for x,y in reversed(cur)]
d.polygon(poly,fill=(150,130,222,255))
paste(tr)
# --- wide straps painted only on skin pixels
sl=layer(); d=ImageDraw.Draw(sl)
def strap(cx,top,bot,w):
    d.polygon([((cx-w/2)*S,top*S),((cx+w/2)*S,top*S),((cx+w/2+4)*S,bot*S),((cx-w/2-4)*S,bot*S)],fill=(160,140,226,255))
cxl=topy[min(topy,key=lambda x:abs(x-(xl+75)))]
strap(xl+75,880,topy[xl+75]+14,54)
strap(xr-95,880,topy[xr-95]+14,54)
skin_or=skin|(((rgb[:,:,2]-rgb[:,:,0])>25)&(rows<945)&(rows>860))
skinmask=Image.fromarray((skin_or*255).astype('uint8')).resize((im.width*S,im.height*S),Image.NEAREST)
# dilate skin mask to include thin existing straps
sk2=Image.new('RGBA',sl.size,(0,0,0,0)); sk2.paste(sl,(0,0),skinmask)
paste(sk2)
# existing thin straps remain (lavender) -> covered by wide ones
# --- high-leg cut corners (skin colour)
lc=layer(); d=ImageDraw.Draw(lc)
sk=(247,212,188,255)
def cut(side):
    if side=='l':
        x0=xl-30; pts=[(x0,1360)]+[(x0+ (150*(t/20)**1.8), 1360+(Y1-1360)*(t/20)) for t in range(0,21)]+[(x0,Y1+4)]
    else:
        x0=xr+30; pts=[(x0,1360)]+[(x0-(150*(t/20)**1.8), 1360+(Y1-1360)*(t/20)) for t in range(0,21)]+[(x0,Y1+4)]
    d.polygon([(x*S,y*S) for x,y in pts],fill=sk)
cut('l'); cut('r')
cm=Image.new('L',lc.size,0); cm.paste(mask4,(0,0)); 
lc2=Image.new('RGBA',lc.size,(0,0,0,0)); lc2.paste(lc,(0,0),cm); paste(lc2)
# --- sun hat (drawn over hair top, behind nothing else; phone top y~488)
h=layer(); d=ImageDraw.Draw(h)
cx=465
straw=(243,208,142,255); straw2=(226,184,112,255); band=(240,120,110,255)
# crown
d.rounded_rectangle(((cx-125)*S,258*S,(cx+125)*S,400*S),radius=70*S,fill=straw)
# brim
d.ellipse(((cx-300)*S,350*S,(cx+300)*S,440*S),fill=straw2)
d.ellipse(((cx-300)*S,340*S,(cx+300)*S,425*S),fill=straw)
# crown lower part redraw above brim front
d.rectangle(((cx-125)*S,330*S,(cx+125)*S,386*S),fill=straw)
d.rectangle(((cx-125)*S,340*S,(cx+125)*S,372*S),fill=band)
# keep inside preview: clip
h=h.resize(im.size,Image.LANCZOS)
clip=Image.new('L',im.size,0); ImageDraw.Draw(clip).rectangle((0,Y0,im.width,Y1),fill=255)
h2=Image.new('RGBA',im.size,(0,0,0,0)); h2.paste(h,(0,0),clip)
im=Image.alpha_composite(im,h2)
# restore original alpha corners
oa=np.array(orig)[:,:,3]; arr=np.array(im); arr[:,:,3]=oa; im=Image.fromarray(arr)
# --- thumbnail rebuild
prev=im.convert('RGB').crop((0,Y0,906,Y1))
s=121/906
pr=prev.resize((121,int(1245*s)),Image.LANCZOS)
tcrop=pr.crop((4,28,4+113,28+111))
thumb=im.copy(); box=(70,1655,183,1766)
# original thumbnail rounded inner shape: reuse by mask from non-border region -> approximate rounded rect inner mask
m=Image.new('L',(113*4,111*4),0); ImageDraw.Draw(m).rounded_rectangle((0,0,113*4-1,111*4-1),radius=14*4,fill=255); m=m.resize((113,111),Image.LANCZOS)
# take border-free: inside region of original thumb already has bg from original; paste new content with mask
base=im.convert('RGB'); base.paste(tcrop,(70,1655),m)
out=base.convert('RGBA'); oarr=np.array(out); oarr[:,:,3]=oa; im=Image.fromarray(oarr)
im.save('selfie_1_camera_swim_frameless.png',optimize=True)
print('saved')
