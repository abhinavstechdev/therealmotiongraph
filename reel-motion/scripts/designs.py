"""Three layouts for a shared, topic-independent idea brief."""
import math
from functools import lru_cache
from PIL import Image,ImageDraw,ImageFont,ImageOps,ImageFilter
import numpy as np
from scene import Scene, ASSETS, LZ, place

def ease(f,a,b):
    u=min(1,max(0,(f-a)/(b-a)))
    return u*u*(3-2*u)

def out(f,a,b):
    return 1-(1-min(1,max(0,(f-a)/(b-a))))**3

def validate_job(j):
    for key in ('headline','hook','idea','art'):
        if not isinstance(j.get(key),str) or not j[key].strip():
            raise ValueError('Missing '+key)
    for key,n in [('sections',2),('lists',2),('narration',3)]:
        if not isinstance(j.get(key),list) or len(j[key])!=n:raise ValueError(f'Expected {n} items in {key}')
    if any(not isinstance(row,list) or len(row)!=3 for row in j['lists']):
        raise ValueError('Use three labels in each section')
    strings=j['sections']+j['lists'][0]+j['lists'][1]+j['narration']
    if any(not isinstance(s,str) or not s.strip() for s in strings):raise ValueError('Empty or invalid text')
    if len(j['headline'])>24 or len(j['hook'])>42 or max(map(len,strings[:-3]))>25:
        raise ValueError('Shorten the display copy. See the idea brief.')

class Graphics:
    @lru_cache(maxsize=120)
    def ink(self,txt,size,maxwidth,serif,weight,angle):
        font=ImageFont.truetype(str(ASSETS/('Bodoni.ttf' if serif else 'Montserrat.ttf')),220)
        font.set_variation_by_axes([int(weight),16] if serif else [int(weight)])
        l,t,r,b=font.getbbox(txt)
        mask=Image.new('L',(r-l+32,b-t+32))
        ImageDraw.Draw(mask).text((16-l,16-t),txt,255,font=font)
        mask=mask.crop(mask.getbbox())
        k=min(size/220,maxwidth/mask.width)*self.s
        mask=mask.resize((max(1,round(k*mask.width)),max(1,round(k*mask.height))),LZ)
        if angle:mask=mask.rotate(angle,Image.Resampling.BICUBIC,expand=True)
        return mask

    def label(self,img,txt,x,y,size,maxwidth,col,alpha=1,weight=None,serif=False,align='left',angle=0):
        if alpha<=0:return
        w=weight or self.style['serif_weight' if serif else 'weight']
        mask=self.ink(txt,size,maxwidth,serif,w,angle)
        px,py=self.pt(x,y)
        if align=='center':px-=mask.width//2
        if align=='right':px-=mask.width
        place(img,mask,(px,py-mask.height//2),col,alpha)

    def stages(self,art,sticker=False):
        self.artwork(art,sticker)
        self.images=[(self.large,self.small,self.ratio)]
        if self.j.get('art_second'):
            self.artwork(art.parent/self.j['art_second'],sticker)
            self.images.append((self.large,self.small,self.ratio))
        self.switch(False)

    def switch(self,second):
        self.large,self.small,self.ratio=self.images[-1 if second else 0]

    def artwork(self,path,sticker=False):
        raw=Image.open(path).convert('RGBA')
        a=raw.getchannel('A')
        box=a.point(lambda i:255 if i>60 else 0).getbbox()
        if a.getextrema()[0]>0 or not box:raise ValueError('Supply an isolated transparent PNG')
        raw=raw.crop(box)
        if raw.height>raw.width*1.8:raise ValueError('Use compact artwork')
        raw=raw.resize(self.pt(760,760*raw.height/raw.width),LZ)
        if sticker:
            import cv2
            n=round(12*self.s)
            raw=ImageOps.expand(raw,n)
            border=cv2.dilate(np.array(raw.getchannel('A')),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*n+1,2*n+1)))
            cut=Image.new('RGBA',raw.size,'#fffdf7')
            cut.putalpha(Image.fromarray(border))
            cut.alpha_composite(raw)
            raw=cut
        self.large=raw
        self.ratio=raw.height/raw.width
        g=ImageOps.grayscale(raw)
        self.small=Image.merge('RGBA',(g,g,g,raw.getchannel('A'))).resize(self.pt(185,185*self.ratio),LZ)

class Editorial(Graphics,Scene):
    """Keep the spin, text cadence and parallax but allow different word lengths."""
    def typefaces(self,job):
        self.j=job

    def __init__(self,job,style,art,width):
        super().__init__(job,style,art,width)
        self.stages(art)

    def frame(self,f):
        self.switch(f>=360)
        a=self.type[f]
        j=self.j
        img=self.background(f)
        if f<152:
            q=self.opening[f]
            self.accents(img,q)
            place(img,self.stem.crop((0,round(37*self.s),self.stem.width,self.stem.height)),self.pt(327,755),'#a5a5a5',min(1,(251-q['stem_G'])/86))
            if j.get('letter_slot'):
                left,right=j['letter_slot']
                # Fit a grayscale illustration into one letter of the headline.
                size=172
                widths=[self.ink(t,size,620,False,self.style['weight'],0).width/self.s for t in (left,right)]
                scale=min(1,602/(sum(widths)+152))
                center=360+(widths[0]-widths[1])*scale/2
                for text,direction in ((left,-1),(right,1)):
                    mask=self.ink(text,round(size*scale),620,False,self.style['weight'],0)
                    x=round((center+direction*76*scale)*self.s)-(mask.width if direction<0 else 0)
                    place(img,mask,(x,round(693*self.s)-mask.height),'#0a0a0a',a['title']/100)
                if f>0:self.art(img,True,center+q['gray_x']-330,q['gray_y']-2,q['gray_deg'],q['gray_scale']*.93*scale*min(1,.88/self.ratio),1)
            else:
                if f>0:self.art(img,True,q['gray_x']+30,q['gray_y']-180,q['gray_deg'],q['gray_scale']*min(1,.91/self.ratio),1)
                self.label(img,j['headline'],360,618,141,600,'#101010',a['title']/100,align='center')
            words=j['hook'].split()
            slots=['operates','in','two','distinct','modes']
            widths=[self.ink(t,38,700,False,650,0).width/self.s for t in words]
            scale=min(1,615/(sum(widths)+12*(len(words)-1)))
            x=360-scale*(sum(widths)+12*(len(words)-1))/2
            for i,word in enumerate(words):
                key=slots[round(4*i/max(1,len(words)-1))]
                self.label(img,word,x,727+self.style['title_lift']*a.get('dy_'+key,0),38*scale,620,
                    self.style['accent'] if i==len(words)-1 else '#141414',a[key]/100,weight=650)
                x+=(widths[i]+12)*scale
        if 130<=f<=585:
            t=self.track[f]
            k=t['scale']*min(1,.83/self.ratio)
            k*=1+(self.style['closeup']-1)*min(1,max(0,(t['scale']-1)/.65))
            shift=ease(f,360,384) if len(self.images)>1 else 0
            self.art(img,False,t['x']+85*shift,t['y']-22*shift,t['deg']*(self.style['float'] if f>=157 else 1),k,(t['chroma_pct'] or 100)/100)
        for n,keys in enumerate([('Fast','Automatic','Unconscious'),('Slow','Conscious','Effort')]):
            x,y,m=(64,250,530) if n==0 else (286,916,388)
            alpha=ease(f,179,205)*(1-ease(f,351,365)) if n==0 else ease(f,369,390)*(1-ease(f,571,582))
            self.label(img,j['sections'][n].upper(),x,y-73,28,m,self.style['accent'],alpha,weight=750)
            for i,key in enumerate(keys):
                self.label(img,'• '+j['lists'][n][i],x,y+i*95,75,m,'#272626',a[key]/100,serif=True)
        return img

class Poster(Graphics):
    pt=Scene.pt
    art=Scene.art

    def __init__(self,job,style,art,width,preset):
        self.j,self.style,self.preset=job,style,preset
        self.W,self.H,self.s=width,round(width*16/9),width/720
        self.accent=style['accent']
        self.stages(art,preset=='cutout')
        self.pages=[self.back(i) for i in range(3)]

    def back(self,i):
        s=self.s
        if self.preset=='orbit':
            y,x=np.ogrid[:self.H,:self.W]
            d=np.exp(-((x/s-360)**2+(y/s-555)**2)/132000)
            base=np.stack([7+23*d,13+45*d,32+107*d],axis=2)
            img=Image.fromarray(base.astype('uint8'))
            draw=ImageDraw.Draw(img)
            for x in range(36,720,36):
                for y in range(70,1210,36):
                    if 245<y<870 and abs(x-360)<248:continue
                    draw.ellipse(self.pt(x-1,y-1,x+1,y+1),fill=tuple(int(v*min(2,self.style['grid'])) for v in (37,62,90)))
            for r in (236,266,297):
                draw.ellipse(self.pt(360-r,540-r,360+r,540+r),outline='#30517D',width=max(1,round(s)))
            for n in range(96):
                theta=n*math.pi/48
                co,si=math.cos(theta),math.sin(theta)
                draw.line([self.pt(360+co*r,540+si*r) for r in (301,317 if n%8==0 else 306)],
                    fill='#6992B8' if n%8==0 else '#36567D',width=max(1,round(1.4*s)))
            return img
        rgb=['#ffe8ba','#ffdf53','#ffecce'][i]
        img=Image.new('RGB',(self.W,self.H),rgb)
        draw=ImageDraw.Draw(img)
        draw.polygon([self.pt(x,y) for x,y in [(-10,282),(720,185),(720,750),(0,842)]],
                     self.accent if i!=2 else '#ffcd27')
        # Offset halftone field and two trimmed registration bars.
        for y in range(252,822,14):
            for x in range(0,730,14):
                if y>836-x*.13 or y<292-x*.13:continue
                rad=3.25*max(0,1-x/535)*self.style['grid']
                if rad>.45:draw.ellipse(self.pt(x-rad,y-rad,x+rad,y+rad),fill='#ae3b23' if i!=2 else '#ef9e23')
        for x in range(45,683,16):
            draw.line([self.pt(x,1188),self.pt(x+7,1176)],fill='#211814',width=max(1,round(3*s)))
        noise=np.random.default_rng(532).normal(0,3,(self.H,self.W,1))
        return Image.fromarray(np.clip(np.asarray(img)+noise,0,255).astype('uint8'))

    def frame(self,f):
        if self.preset=='orbit':return self.orbit(f)
        for cut in (143,332):
            if cut<=f<cut+18:
                page=0 if cut==143 else 1
                first=self.paper(f,page)
                second=self.paper(f,page+1)
                x=round(self.W*(1-ease(f,cut,cut+18)))
                first.paste(second,(x,0))
                return first
        return self.paper(f,0 if f<143 else 1 if f<332 else 2)

    def orbit(self,f):
        j=self.j
        img=self.pages[0].copy()
        step=0 if f<149 else 1 if f<335 else 2
        self.switch(step==2)
        start=[0,149,335][step]
        end=[149,335,592][step]
        lift=(1-out(f,start,start+32))*38*self.style['title_lift']
        visible=out(f,start,start+21)*(1-ease(f,end-13,end))
        ink='#f5faff'
        blue='#a6c5ef'
        draw=ImageDraw.Draw(img)
        self.label(img,j['headline'].upper(),50,84,24,460,self.accent,weight=750)
        self.label(img,f'0{step+1}   /   03',668,84,22,125,blue,align='right')
        # Arc lengths represent the elapsed fraction of this chapter.
        a=-90+360*(f-start)/(end-start)
        draw.arc(self.pt(63,243,657,837),-90,a,fill=self.accent,width=max(2,round(4*self.s)))
        px=360+297*math.cos(math.radians(a))
        py=540+297*math.sin(math.radians(a))
        draw.ellipse(self.pt(px-6,py-6,px+6,py+6),fill=self.accent)
        y=540+math.sin(f*.039)*9*self.style['float']+150*(1-out(f,0,46))
        zoom=1.08+.075*math.sin(f*.019)+.26*(1-visible)
        theta=3*math.sin(f*.026)*self.style['float']-19*(1-out(f,0,45))
        self.art(img,False,360,y,theta,zoom*min(1,.89/self.ratio)*self.style['closeup'],out(f,0,18))
        if step==0:
            self.label(img,j['headline'],360,950+lift,111,620,ink,visible,align='center')
            self.label(img,j['hook'],360,1068+lift,42,610,self.accent,ease(f,28,55)*visible,align='center')
        else:
            self.label(img,j['sections'][step-1],52,902+lift,72,605,ink,visible)
            for n,word in enumerate(j['lists'][step-1]):
                t=out(f,start+14+n*34,start+40+n*34)*visible
                yy=990+n*74
                self.label(img,f'0{n+1}',54,yy,22,52,self.accent,t)
                self.label(img,word,125+48*(1-t),yy,42,495,blue,t,weight=520)
        for cut in (149,335):
            if abs(f-cut)<16:
                sy=round((f-cut+16)*40)
                draw.line([self.pt(0,sy),self.pt(720,sy)],fill=self.accent,width=max(1,round(3*self.s)))
        draw.line([self.pt(50,1207),self.pt(670,1207)],fill='#36587b',width=max(1,round(self.s)))
        draw.line([self.pt(50,1207),self.pt(50+620*f/591,1207)],fill=self.accent,width=max(1,round(3*self.s)))
        return img

    def paper(self,f,step):
        img=self.pages[step].copy()
        self.switch(step==2)
        start=[0,143,332][step]
        age=f-start
        j=self.j
        dark='#201813'
        draw=ImageDraw.Draw(img)
        turn=age//4*4
        w=self.style['weight']
        title=j['headline'] if not step else j['sections'][step-1]
        self.label(img,title.upper(),360,142-140*(1-out(age,0,20)),122,646,dark,weight=w,align='center',angle=3)
        # Print-style radial burst and die-cut silhouette on held exposures.
        phase=turn*.003
        polygon=[]
        for i in range(36):
            r=304 if i%2==0 else 198
            ang=math.pi*i/18+phase
            polygon.append(self.pt(360+r*math.cos(ang),522+r*math.sin(ang)))
        draw.polygon(polygon,fill='#fff4da' if step!=2 else self.accent)
        pop=out(age,2,24)+.085*math.sin(math.pi*ease(age,8,31))
        k=1.17*pop*self.style['closeup']*min(1,.88/self.ratio)
        tilt=[-8,8,-5][step]+2.5*math.sin(turn*.053)*self.style['float']
        if k>.03:self.art(img,False,360,510,tilt,k,1)
        if not step:
            split=j['hook'].split()
            at=max(1,len(split)//2)
            for n,t in enumerate((' '.join(split[:at]),' '.join(split[at:]))):
                if not t:continue
                q=out(age,24+13*n,43+13*n)
                self.label(img,t,360+(1-q)*(-650 if n==0 else 650),910+n*124,102,619,dark,weight=w,align='center',angle=3)
        else:
            for i,word in enumerate(j['lists'][step-1]):
                q=out(age,17+i*29,34+i*29)
                if not q:continue
                y=876+i*99
                x=64-(1-q)*570*self.style['title_lift']
                draw.ellipse(self.pt(x,y-28,x+56,y+28),fill=dark)
                self.label(img,str(i+1),x+28,y,28,37,'#fff5dc',align='center')
                self.label(img,word,x+83,y,68,515,dark,weight=w)
        self.label(img,j['headline'].upper(),48,1226,23,480,dark)
        self.label(img,['01 / 03','02 / 03','03 / 03'][step],675,1226,23,140,dark,align='right')
        return img

