import sys, json, glob, os
from PIL import Image, ImageDraw, ImageFont
W,H=1080,1350
NAVY=(32,40,62); BRAND=(63,75,107); RED=(184,71,61); WHITE=(255,255,255); SOFT=(205,210,226)
def font(w,s):
    p=glob.glob(f"/usr/share/fonts/truetype/google-fonts/Poppins-{w}.ttf")
    return ImageFont.truetype(p[0] if p else "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf",s)
d=json.load(open(sys.argv[1]))
im=Image.new("RGB",(W,H),NAVY); dr=ImageDraw.Draw(im)
# white header with logo
HB=230
dr.rectangle([0,0,W,HB],fill=WHITE)
dr.rectangle([0,HB,W,HB+10],fill=RED)
logo=Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","assets","logo.png")).convert("RGB")
lh=170; lw=int(logo.width*lh/logo.height); logo=logo.resize((lw,lh),Image.LANCZOS)
im.paste(logo,(70,(HB-lh)//2))
sf=font("SemiBold",26)
for i,t in enumerate(["Alinhamento • Balanceamento","Pneus • Rodas"]):
    tw=dr.textlength(t,font=sf); dr.text((W-70-tw,78+i*40),t,font=sf,fill=BRAND)
def wrap(text,f,maxw):
    words=text.split(); lines=[]; cur=""
    for w in words:
        t=(cur+" "+w).strip()
        if dr.textlength(t,font=f)<=maxw: cur=t
        else: lines.append(cur); cur=w
    if cur: lines.append(cur)
    return lines
import math, random
def star(cx,cy,r,fill):
    pts=[]
    for i in range(10):
        a=-math.pi/2+i*math.pi/5; rr=r if i%2==0 else r*0.42
        pts.append((cx+rr*math.cos(a),cy+rr*math.sin(a)))
    dr.polygon(pts,fill=fill)
if d.get("decor")=="natal":
    GOLD=(232,190,90)
    for (sx,sy,sr) in [(950,330,44),(1015,425,20),(905,430,14)]:
        star(sx,sy,sr,GOLD)
y=HB+70
if d.get("kicker"):
    kf=font("SemiBold",30); tw=dr.textlength(d["kicker"].upper(),font=kf)
    dr.rounded_rectangle([80,y,80+tw+40,y+56],radius=28,fill=RED)
    dr.text((100,y+9),d["kicker"].upper(),font=kf,fill=WHITE); y+=90
tf=font("Bold",d.get("title_size",70))
for ln in wrap(d["title"],tf,W-160):
    dr.text((80,y),ln,font=tf,fill=WHITE); y+=int(tf.size*1.15)
y+=36
bf=font("Medium",d.get("body_size",38)); n=1
for item in d.get("items",[]):
    lines=wrap(item,bf,W-160-90)
    dr.ellipse([80,y+2,140,y+62],fill=RED)
    nf=font("Bold",34); num=str(n); nw=dr.textlength(num,font=nf)
    dr.text((110-nw/2,y+8),num,font=nf,fill=WHITE)
    yy=y+6
    for ln in lines:
        dr.text((170,yy),ln,font=bf,fill=WHITE); yy+=int(bf.size*1.3)
    y=max(yy,y+64)+d.get("gap",30); n+=1
for para in d.get("paragraphs",[]):
    for ln in wrap(para,bf,W-160):
        dr.text((80,y),ln,font=bf,fill=WHITE); y+=int(bf.size*1.3)
    y+=20
if d.get("decor")=="natal":
    GREEN=(46,120,86); GOLD=(232,190,90)
    tx=540; base=H-230
    tiers=[(base,190,95),(base-75,150,85),(base-145,110,80)]
    dr.rectangle([tx-22,base,tx+22,base+22],fill=(120,80,50))
    for (by,hw,h) in tiers:
        dr.polygon([(tx-hw,by),(tx+hw,by),(tx,by-h-40)],fill=GREEN)
    star(tx,base-230,34,GOLD)
    for (ox,oy,c) in [(-90,-20,RED),(70,-35,WHITE),(-40,-95,WHITE),(50,-110,RED),(-15,-170,RED),(120,-10,GOLD),(-130,-12,GOLD)]:
        dr.ellipse([tx+ox-11,base+oy-11,tx+ox+11,base+oy+11],fill=c)
# footer
dr.rectangle([0,H-190,W,H],fill=RED)
dr.text((80,H-165),d.get("cta","Sem agendamento: é só chegar!"),font=font("Bold",40),fill=WHITE)
dr.text((80,H-105),"Rua Dr. Heitor Blum, 416 – Estreito  |  (48) 3248-2007",font=font("Medium",28),fill=WHITE)
dr.text((80,H-65),"Seg a sex, 8h às 18h",font=font("Medium",28),fill=WHITE)
out=sys.argv[2]
im.quantize(colors=32,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE).save(out,optimize=True) if out.endswith(".png") else im.save(out,quality=92)
print("ok",y)
