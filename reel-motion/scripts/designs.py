"""Editorial layout for a topic-independent idea brief."""
from functools import lru_cache
from PIL import Image,ImageDraw,ImageFont,ImageOps
from scene import Scene, ASSETS, LZ, place

def ease(f,a,b):
    u=min(1,max(0,(f-a)/(b-a)))
    return u*u*(3-2*u)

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

    def stages(self,art):
        self.artwork(art)
        self.images=[(self.large,self.small,self.ratio)]
        if self.j.get('art_second'):
            self.artwork(art.parent/self.j['art_second'])
            self.images.append((self.large,self.small,self.ratio))
        self.switch(False)

    def switch(self,second):
        self.large,self.small,self.ratio=self.images[-1 if second else 0]

    def artwork(self,path):
        raw=Image.open(path).convert('RGBA')
        a=raw.getchannel('A')
        box=a.point(lambda i:255 if i>60 else 0).getbbox()
        if a.getextrema()[0]>0 or not box:raise ValueError('Supply an isolated transparent PNG')
        raw=raw.crop(box)
        if raw.height>raw.width*1.8:raise ValueError('Use compact artwork')
        raw=raw.resize(self.pt(760,760*raw.height/raw.width),LZ)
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
