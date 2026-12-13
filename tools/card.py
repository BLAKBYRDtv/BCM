import json, textwrap, os
from datetime import date
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import art
F=os.path.expanduser('~/.fonts/')
def f(n,s): return ImageFont.truetype(F+n,s)
EMB=Image.open('/home/claude/bcm/img/emblem.png').convert('RGBA')
GOLD=(232,184,74); PEARL=(238,241,248); MIST=(200,208,230)
def wrap(draw,text,font,maxw):
    words=text.split(); lines=[]; cur=''
    for w in words:
        t=(cur+' '+w).strip()
        if draw.textlength(t,font=font)<=maxw: cur=t
        else: lines.append(cur); cur=w
    if cur: lines.append(cur)
    return lines
def overlay(im):
    W,H=im.size; ov=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(ov)
    for y in range(0,330):
        a=int(215*(1-y/330)**1.4); d.line([(0,y),(W,y)],fill=(5,11,31,a))
    for y in range(640,H):
        t=(y-640)/(H-640); a=int(245*min(1,t*1.35)**1.2); d.line([(0,y),(W,y)],fill=(5,11,31,a))
    return Image.alpha_composite(im.convert('RGBA'),ov)
def make(r, idx, out):
    scene,pal=art.pick(r['image'],r['occasion'])
    tmp=f'/tmp/scene_{idx}.png'; art.render(scene,pal,idx*7+1,tmp)
    im=Image.open(tmp).filter(ImageFilter.GaussianBlur(0.6)); im=overlay(im); d=ImageDraw.Draw(im); W,H=im.size
    dd=date.fromisoformat(r['date']); lab=('DAILY PRAYER  ·  '+dd.strftime('%A, %B ')+str(dd.day)).upper()
    fl=f('HankenGrotesk-SemiBold.ttf',26)
    tw=d.textlength(lab,font=fl)+ (len(lab)*3)
    # letterspaced label
    x=(W-tw)/2
    for ch in lab:
        d.text((x,60),ch,font=fl,fill=GOLD); x+=d.textlength(ch,font=fl)+3
    if r['occasion']:
        fo=f('HankenGrotesk-Regular.ttf',26); o=r['occasion']
        d.text(((W-d.textlength(o,font=fo))/2,102),o,font=fo,fill=PEARL)
    ft=f('BodoniModa-Italic.ttf',72)
    tl=wrap(d,r['title'],ft,W-140); y=150
    for l in tl: d.text(((W-d.textlength(l,font=ft))/2,y),l,font=ft,fill=(255,255,255)); y+=84
    # verse block in bottom
    size=46
    while True:
        fv=f('BodoniModa-Medium.ttf',size); lines=wrap(d,'“'+r['verse']+'”',fv,W-150)
        hgt=len(lines)*int(size*1.32)
        if hgt<=330 or size<=30: break
        size-=2
    yv=H-230-hgt
    for l in lines: d.text(((W-d.textlength(l,font=fv))/2,yv),l,font=fv,fill=PEARL); yv+=int(size*1.32)
    fr=f('HankenGrotesk-SemiBold.ttf',30); ref=r['ref'].upper()+'  (KJV)'
    d.text(((W-d.textlength(ref,font=fr))/2,yv+14),ref,font=fr,fill=GOLD)
    # footer: emblem pill + name
    pill_w,pill_h=150,64; px=(W-pill_w-20-d.textlength('BELIEVERS CHOICE MINISTRIES',font=f('HankenGrotesk-SemiBold.ttf',24)))/2; py=H-112
    d.rounded_rectangle([px,py,px+pill_w,py+pill_h],radius=14,fill=(247,243,234))
    e=EMB.copy(); e.thumbnail((pill_w-24,pill_h-14)); im.alpha_composite(e,(int(px+(pill_w-e.width)/2),int(py+(pill_h-e.height)/2)))
    fn=f('HankenGrotesk-SemiBold.ttf',24); d.text((px+pill_w+20,py+18),'BELIEVERS CHOICE MINISTRIES',font=fn,fill=PEARL)
    im.convert('RGB').save(out,quality=90)
    return scene,pal
if __name__=='__main__':
    rows=[r for r in json.load(open('prayers.json')) if r['date']>='2026-12-14']
    os.makedirs('cards',exist_ok=True)
    import sys
    sel=rows if len(sys.argv)<2 else [rows[int(i)] for i in sys.argv[1:]]
    for r in sel:
        i=rows.index(r); s=make(r,i,f"cards/BCM-Daily-Prayer-{r['date']}.jpg"); print(r['date'],s)
