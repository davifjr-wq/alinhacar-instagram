import sys, math, random, os, json
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
K=2; W,H=1080*K,1350*K
D=json.load(open(sys.argv[1]))
ROOT=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..")
GF="/usr/share/fonts/truetype/google-fonts/"
def lora(size,italic=True,weight="Bold"):
    f=ImageFont.truetype(GF+("Lora-Italic-Variable.ttf" if italic else "Lora-Variable.ttf"),size)
    try: f.set_variation_by_name(weight)
    except Exception: pass
    return f
def mont(size,w="Medium"):
    f=ImageFont.truetype(GF+"ofl/montserrat/Montserrat[wght].ttf",size)
    try: f.set_variation_by_name(w)
    except Exception: pass
    return f
rnd=random.Random(12)
# background radial gradient
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
cx,cy=W*0.5,H*0.42
r=np.sqrt(((xx-cx)/W)**2+((yy-cy)/H)**2)
t=np.clip(r/0.75,0,1)[...,None]
c0=np.array([52,66,104],np.float32); c1=np.array([14,19,34],np.float32)
bg=(c0*(1-t)+c1*t).astype(np.uint8)
# bokeh layer at quarter size
q=np.zeros((H//4,W//4,3),np.float32)
for i in range(55):
    x=rnd.uniform(0,W//4); y=rnd.uniform(0,H//4)
    # keep center text area lighter on bokeh
    if 0.18*W/4<x<0.82*W/4 and 0.30*H/4<y<0.72*H/4 and rnd.random()<0.8: continue
    rad=rnd.uniform(5,28); a=rnd.uniform(0.10,0.30)
    col=rnd.choice([(232,180,80),(255,200,110),(230,150,70),(200,90,70)])
    cv2.circle(q,(int(x),int(y)),int(rad),tuple(c*a for c in col),-1,lineType=cv2.LINE_AA)
q=cv2.GaussianBlur(q,(0,0),5)
q=cv2.resize(q,(W,H),interpolation=cv2.INTER_LINEAR)
img=np.clip(bg.astype(np.float32)+q,0,255).astype(np.uint8)
im=Image.fromarray(img).convert("RGBA")
# ornaments hanging from top
GOLD=(226,184,92); RED=(176,44,40)
def bauble(cxb,cyb,rr,base):
    lay=Image.new("RGBA",(W,H),(0,0,0,0)); d=ImageDraw.Draw(lay)
    # shading: concentric circles from dark edge to lighter highlight offset
    steps=40
    for s in range(steps):
        f=s/steps; r_=rr*(1-f)
        ox=-rr*0.30*f; oy=-rr*0.30*f
        col=tuple(int(min(255,c*(0.55+0.75*f))) for c in base)
        d.ellipse([cxb+ox-r_,cyb+oy-r_,cxb+ox+r_,cyb+oy+r_],fill=col+(255,))
    # specular
    hl=Image.new("RGBA",(W,H),(0,0,0,0)); hd=ImageDraw.Draw(hl)
    hd.ellipse([cxb-rr*0.55,cyb-rr*0.62,cxb-rr*0.15,cyb-rr*0.30],fill=(255,255,255,150))
    hl=hl.filter(ImageFilter.GaussianBlur(rr*0.08))
    lay=Image.alpha_composite(lay,hl)
    # cap
    d=ImageDraw.Draw(lay)
    d.rounded_rectangle([cxb-rr*0.22,cyb-rr*1.12,cxb+rr*0.22,cyb-rr*0.92],radius=6,fill=(200,160,80,255))
    d.ellipse([cxb-rr*0.09,cyb-rr*1.28,cxb+rr*0.09,cyb-rr*1.10],outline=(220,180,90,255),width=6)
    return lay
dr=ImageDraw.Draw(im)
orn=[(0.10,330,78,RED),(0.20,180,52,GOLD),(0.83,240,64,GOLD),(0.93,420,88,RED),(0.73,120,40,RED)]
if not D.get("ornaments",True): orn=[]
for fx,length,rr,col in orn:
    x=fx*W; ycen=length*K/1.0+rr*K
    dr.line([x,0,x,ycen-rr*K*1.25],fill=GOLD+(200,),width=3*K)
for fx,length,rr,col in orn:
    x=fx*W; ycen=length*K+rr*K
    im=Image.alpha_composite(im,bauble(x,ycen,rr*K,col))
# optional icon in the top area
if D.get("icon") in ("volante","roda"):
    lay=Image.new("RGBA",(W,H),(0,0,0,0)); ld=ImageDraw.Draw(lay)
    cx_,cy_=W/2,285*K; R=175*K
    G1=(236,196,110,255); G2=(196,150,70,255)
    # soft glow
    glow=Image.new("RGBA",(W,H),(0,0,0,0)); ImageDraw.Draw(glow).ellipse([cx_-R*1.25,cy_-R*1.25,cx_+R*1.25,cy_+R*1.25],fill=(232,190,90,60))
    im=Image.alpha_composite(im,glow.filter(ImageFilter.GaussianBlur(40*K)))
    if D["icon"]=="volante":
        ld.ellipse([cx_-R,cy_-R,cx_+R,cy_+R],outline=G1,width=int(34*K))
        hub=52*K
        ld.ellipse([cx_-hub,cy_-hub,cx_+hub,cy_+hub],fill=G1)
        ld.polygon([(cx_-R+20*K,cy_-14*K),(cx_-hub,cy_-26*K),(cx_-hub,cy_+26*K),(cx_-R+20*K,cy_+22*K)],fill=G2)
        ld.polygon([(cx_+R-20*K,cy_-14*K),(cx_+hub,cy_-26*K),(cx_+hub,cy_+26*K),(cx_+R-20*K,cy_+22*K)],fill=G2)
        ld.polygon([(cx_-24*K,cy_+hub-6*K),(cx_+24*K,cy_+hub-6*K),(cx_+16*K,cy_+R-18*K),(cx_-16*K,cy_+R-18*K)],fill=G2)
        ld.ellipse([cx_-18*K,cy_-18*K,cx_+18*K,cy_+18*K],fill=(176,44,40,255))
    else:
        ld.ellipse([cx_-R,cy_-R,cx_+R,cy_+R],fill=(20,24,36,255))
        for i in range(36):
            a=i*math.pi/18
            ld.line([cx_+R*0.93*math.cos(a),cy_+R*0.93*math.sin(a),cx_+R*math.cos(a),cy_+R*math.sin(a)],fill=(60,66,84,255),width=int(10*K))
        r2=R*0.62
        ld.ellipse([cx_-r2,cy_-r2,cx_+r2,cy_+r2],fill=G2)
        ld.ellipse([cx_-r2*0.86,cy_-r2*0.86,cx_+r2*0.86,cy_+r2*0.86],fill=(30,36,54,255))
        for i in range(5):
            a=-math.pi/2+i*2*math.pi/5
            ld.line([cx_,cy_,cx_+r2*0.86*math.cos(a),cy_+r2*0.86*math.sin(a)],fill=G1,width=int(22*K))
        ld.ellipse([cx_-26*K,cy_-26*K,cx_+26*K,cy_+26*K],fill=G1)
    # vibration arcs
    for side in (-1,1):
        for j,off in enumerate((40,80,120)):
            rr=R+off*K/1.2
            bbox=[cx_-rr,cy_-rr,cx_+rr,cy_+rr]
            start=-25 if side==1 else 155
            ld.arc(bbox,start=start,end=start+50,fill=(236,196,110,int(220-60*j)),width=int(7*K))
    im=Image.alpha_composite(im,lay)
dr=ImageDraw.Draw(im)
# sparkles
def sparkle(x,y,s,a=255):
    dr.polygon([(x,y-s),(x+s*0.18,y-s*0.18),(x+s,y),(x+s*0.18,y+s*0.18),(x,y+s),(x-s*0.18,y+s*0.18),(x-s,y),(x-s*0.18,y-s*0.18)],fill=(255,236,190,a))
for (x,y,s) in [(0.30,0.24,26),(0.66,0.20,18),(0.12,0.60,20),(0.90,0.62,28),(0.22,0.80,14),(0.80,0.84,16)]:
    if D.get("icon") and y<0.35: continue
    sparkle(x*W,y*H,s*K)
def ctext(y,txt,font,fill,spacing=0):
    if spacing:
        widths=[dr.textlength(ch,font=font) for ch in txt]; tw=sum(widths)+spacing*(len(txt)-1)
        x=(W-tw)/2
        for ch,w in zip(txt,widths):
            dr.text((x,y),ch,font=font,fill=fill); x+=w+spacing
    else:
        tw=dr.textlength(txt,font=font); dr.text(((W-tw)/2,y),txt,font=font,fill=fill)
# kicker
ctext(D.get("kicker_y",520)*K,D["kicker"],mont(30*K,"SemiBold"),GOLD+(255,),spacing=10*K)
# title with gold gradient
tf=lora(D.get("title_size",168)*K,True,"Bold")
title=D["title"]
tw=dr.textlength(title,font=tf); bb=dr.textbbox((0,0),title,font=tf)
mask=Image.new("L",(W,H),0); ImageDraw.Draw(mask).text(((W-tw)/2,570*K),title,font=tf,fill=255)
grad=np.zeros((H,W,3),np.uint8)
ys=np.linspace(0,1,H)[:,None]
top=np.array([255,231,168]); mid=np.array([226,178,82]); bot=np.array([178,128,48])
g=np.where(ys[...,None]<0.5, top+(mid-top)*(ys[...,None]/0.5), mid+(bot-mid)*((ys[...,None]-0.5)/0.5))
g=np.broadcast_to(g,(H,1,3))
y0,y1=int(600*K),int(800*K)
lin=np.linspace(0,1,y1-y0)[:,None]
band=np.where(lin<0.5, top+(mid-top)*(lin/0.5), mid+(bot-mid)*((lin-0.5)/0.5))
grad[:]=bot; grad[:y0]=top; grad[y0:y1]=band[:,None,:].astype(np.uint8)
shadow=mask.filter(ImageFilter.GaussianBlur(10*K))
sh=Image.new("RGBA",(W,H),(0,0,0,0)); sh.putalpha(shadow.point(lambda p:int(p*0.55)))
im=Image.alpha_composite(im,sh)
gold_img=Image.fromarray(grad).convert("RGBA"); gold_img.putalpha(mask)
im=Image.alpha_composite(im,gold_img)
dr=ImageDraw.Draw(im)
# divider
yd=840*K
dr.line([W/2-200*K,yd,W/2-40*K,yd],fill=GOLD+(220,),width=2*K)
dr.line([W/2+40*K,yd,W/2+200*K,yd],fill=GOLD+(220,),width=2*K)
sparkle(W/2,yd,18*K)
# message
mf=mont(D.get("body_size",36)*K,"Regular")
lines=D.get("lines",[])
if D.get("rows"):
    rf_l=mont(D.get("body_size",36)*K,"SemiBold"); rf_r=mont(D.get("body_size",36)*K,"Regular")
    yr=D.get("rows_y",880)*K; step=D.get("row_step",58)*K
    for left,right in D["rows"]:
        lw_=dr.textlength(left,font=rf_l)
        dr.text((W/2-20*K-lw_,yr),left,font=rf_l,fill=GOLD+(255,))
        dr.text((W/2+20*K,yr),right,font=rf_r,fill=(236,238,245,255))
        yr+=step

y=885*K
for ln in lines:
    if ln: ctext(y,ln,mf,(236,238,245,255))
    y+=56*K if ln else 22*K
# logo badge
logo=Image.open(os.path.join(ROOT,"assets","logo.png")).convert("RGB")
lh=120*K; lw=int(logo.width*lh/logo.height); logo=logo.resize((lw,lh),Image.LANCZOS)
pad=34*K; bw,bh=lw+pad*2,lh+pad*1.2
bx=(W-bw)/2; by=1130*K
sh=Image.new("RGBA",(W,H),(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle([bx,by+8*K,bx+bw,by+bh+8*K],radius=int(bh/2),fill=(0,0,0,120))
im=Image.alpha_composite(im,sh.filter(ImageFilter.GaussianBlur(12*K)))
dr=ImageDraw.Draw(im)
dr.rounded_rectangle([bx,by,bx+bw,by+bh],radius=int(bh/2),fill=(255,255,255,255))
im.paste(logo,(int((W-lw)/2),int(by+pad*0.6)))
dr=ImageDraw.Draw(im)
ctext(1290*K,"Rua Dr. Heitor Blum, 416 · Estreito · (48) 3248-2007",mont(26*K,"Medium"),(235,238,246,255))
out=im.convert("RGB").resize((1080,1350),Image.LANCZOS)
out.save(sys.argv[2],quality=93)
print("ok")
