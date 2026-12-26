"""Draw the registration tracks in references/STYLE.md in source-pixel units."""
import csv, math, re
import numpy as np
import cv2 as cv
from PIL import Image, ImageFont, ImageDraw, ImageFilter, ImageOps
from profiles import ROOT, ASSETS

cv.setNumThreads(3)
LZ = Image.Resampling.LANCZOS
def data():
    raw=(ROOT/'references'/'STYLE.md').read_text('utf8')
    result=[]
    for body in re.findall(r'```csv\n(.*?)```',raw,re.S):
        result.append([{k:float(v or 0) for k,v in r.items()} for r in csv.DictReader(body.splitlines())])
    return result

def fade(mask, alpha):
    if alpha>=.999: return mask
    return mask.point([round(i*max(alpha,0)) for i in range(256)])

def glyph(text,serif,wght,wh):
    font=ImageFont.truetype(str(ASSETS/('Bodoni.ttf' if serif else 'Montserrat.ttf')),320)
    font.set_variation_by_axes([int(wght),16] if serif else [int(wght)])
    l,t,r,b=font.getbbox(text)
    mask=Image.new('L',(r-l+48,b-t+48))
    ImageDraw.Draw(mask).text((24-l,24-t),text,font=font,fill=255,stroke_width=1 if serif else 0)
    return mask.crop(mask.getbbox()).resize(wh,LZ)

def place(img,mask,pos,color,alpha=1):
    if alpha<=0:return
    x,y=pos
    img.paste(color,(x,y,x+mask.width,y+mask.height),fade(mask,alpha))

class Scene:
    def __init__(self,job,style,art,width):
        self.band,self.track,self.opening,self.type,self.reveal,self.grid=data()
        self.style=style
        self.s=width/720
        self.W,self.H=width,round(1280*self.s)
        self.layers={}
        self.base,self.full,self.dark,self.gridmask=self.backdrop()
        self.typefaces(job)
        asset=Image.open(art).convert('RGBA')
        if asset.getchannel('A').getextrema()[0]>0:
            raise ValueError('Use artwork with transparent margins')
        box=asset.getchannel('A').point(lambda p:255 if p>60 else 0).getbbox()
        asset=asset.crop(box)
        self.large=asset.resize(self.pt(780,647),LZ)
        gray=ImageOps.grayscale(asset).point(lambda x: min(255,int(x*1.22+4)))
        self.small=Image.merge('RGBA',(gray,gray,gray,asset.getchannel('A'))).resize(self.pt(180,149),LZ)
        self.stem=Image.new('L',(self.W,self.H))
        pen=ImageDraw.Draw(self.stem)
        pen.polygon([self.pt(x,y) for x,y in [(327,718),(394,718),(382,736),(366,751),(366,1280),(356,1280),(356,751),(338,734)]],fill=255)
        self.stem=self.stem.filter(ImageFilter.GaussianBlur(.9*self.s))
        self.stembox=self.stem.getbbox()
        self.stem=self.stem.crop(self.stembox)

    def pt(self,*values):
        return tuple(round(v*self.s) for v in values)

    def backdrop(self):
        s=self.s
        y,x=np.ogrid[:self.H,:self.W]
        x=x.astype('f')/s
        y=y.astype('f')/s
        radius=np.sqrt(((x-360)/360)**2+.195*((y-640)/640)**2)
        light=np.clip(254.8-24.8*radius,225,254)
        center=np.array([[-80,-65],[0,-15]]+[[r['y'],(r['left']+r['right'])/2] for r in self.band[1:-1]]+[[1279,717],[1360,810]])
        # Smooth the sampled center line and compute distance normal to the curve.
        curve=np.interp(y[:,0],center[:,0],center[:,1]).astype('f')
        curve=cv.GaussianBlur(curve[:,None],(1,0),30*s,borderType=cv.BORDER_REPLICATE)[:,0]
        normal=np.abs(x-curve[:,None])/np.sqrt(1+(np.gradient(curve)*s)**2)[:,None]
        stripe=np.clip(55.5-normal,0,1)
        gray=lambda a: Image.fromarray(np.rint(a).astype('uint8'))
        base=gray(light)
        full=gray(light-stripe*(4+19*np.sin(np.minimum(1,y/1220)*1.55)))
        dark=gray(light-stripe*(35-y*.012))
        # Origin of this tile is 168,18 before the first strong dot.
        tile=Image.new('L',self.pt(792,805))
        draw=ImageDraw.Draw(tile)
        for row in range(44):
            yy=round(row*18.15*s)
            for xx in range(0,tile.width,max(2,round(s*3))):
                draw.line((xx,yy,xx+round(s),yy),20,width=1)
        for col in range(16):
            xx=round((168+25.95*col)*s)
            for yy in range(0,tile.height,max(2,round(s*3))):
                draw.point((xx,yy),26)
            for row in range(1,44):
                yy=round(row*18.15*s)
                rad=1.28*s
                draw.ellipse((xx-rad,yy-rad,xx+rad,yy+rad),84)
        tile=tile.filter(ImageFilter.GaussianBlur(.54*s)).point(lambda k:min(255,k*self.style['grid']))
        return base,full,dark,tile

    def background(self,f):
        if f<151:return self.base.convert('RGB')
        if f>=189: out=self.full.copy()
        else:
            # A moving leading edge followed by a softer trailing gradient.
            sample=self.reveal[f-151]
            ys=[0,40,120,300,480,901,1170,1240,1280]
            levels=list(sample.values())[1:]
            if f<156:levels[4]=0
            levels=[levels[0]]+levels+[levels[-1]]
            row=np.interp(np.arange(self.H)/self.s,ys,levels)
            if f<159:
                limit=[180,196,215,242,268,308,340,380][f-151]
                col=np.clip((limit-np.arange(self.W)/self.s)/(16+10*(f-151)),0,1)
            else:col=1
            strength=np.clip(row/(35-np.arange(self.H)/self.s*.012),0,1)
            mask=np.broadcast_to(strength[:,None]*col,(self.H,self.W))
            out=Image.composite(self.dark,self.base,Image.fromarray((255*mask).astype('uint8')))
        if f>=157:
            q=self.grid[min(46,max(0,f-339))]
            place(out,self.gridmask,self.pt(q['grid_x']-168,q['grid_y_est']-18),36)
        return out.convert('RGB')

    def typefaces(self,job):
        w=self.style['weight']
        def add(key,txt,x,y,b,h,weight=w,serif=False,color='#080808',shadow=True):
            if not txt:return
            mask=glyph(txt,serif,weight,self.pt(b,h))
            pad=round(self.s*10)
            soft=ImageOps.expand(mask,pad).filter(ImageFilter.GaussianBlur(self.s*3.3)) if shadow else None
            self.layers[key]=(mask,soft,self.pt(x,y),color,pad)
        small,left,right=job['title']
        add('our',small,128,583,40,14,w+30,shadow=False)
        add('left',left,93,569,158,127)
        add('right',right,410,568,223,129)
        for name,word,rect in zip(['operate','in','two','distinct','modes'],job['subtitle'],
              [(99,723,116,26),(222,721,22,22),(251,723,52,20),(310,721,104,23),(422,704,195,45)],strict=True):
            add(name,word,*rect,w+30,color=self.style['accent'] if name=='modes' else '#050505',shadow=False)
        for name,word,rect in zip(['Fast','Automatic','Unconscious','Slow','Conscious','Effort'],
                job['lists'][0]+job['lists'][1],
                [(77,244,173,64),(78,338,375,64),(79,439,437,64),(318,803,185,67),
                 (314,904,357,66),(311,1004,311,87)],strict=True):
            x,y,b,h=rect
            # Keep bullets at the optical center of the capitals.
            add(name,word,x+22,y,b-22,h,self.style['serif_weight'],True,'#292929')
            add(name+' dot','•',x,y+22,13,15,600,True,'#303030')
    def text(self,img,name,alpha,dy=0):
        if alpha<=0 or name not in self.layers:return
        mask,soft,(x,y),color,pad=self.layers[name]
        y+=round(self.s*dy)
        if soft is not None:
            place(img,soft,(x-pad,y-pad+1),'#000000',alpha*self.style['shadow'])
        place(img,mask,(x,y),color,alpha)
    def art(self,img,small,x,y,ang,k,alpha):
        source=self.small if small else self.large
        width=(150 if small else 400)*self.s*k
        factor=width/source.width
        theta=np.deg2rad(ang)
        c,s=np.cos(theta),np.sin(theta)
        # Inverse rigid-body mapping, evaluated on a clipped destination tile.
        fullheight=factor*source.height
        w,h=(abs(c)*width+abs(s)*fullheight)/2+2,(abs(s)*width+abs(c)*fullheight)/2+2
        X,Y=x*self.s,y*self.s
        l,t=max(0,math.floor(X-w)),max(0,math.floor(Y-h))
        r,b=min(self.W,math.ceil(X+w)),min(self.H,math.ceil(Y+h))
        if r<=l or b<=t:return
        matrix=(c/factor,s/factor,source.width*.5+(c*(l-X)+s*(t-Y))/factor,
                -s/factor,c/factor,source.height*.5+(-s*(l-X)+c*(t-Y))/factor)
        cut=source.transform((r-l,b-t),Image.Transform.AFFINE,matrix,Image.Resampling.BICUBIC)
        img.paste(cut,(l,t),fade(cut.getchannel('A'),alpha))

    def accents(self,img,q):
        for side in ('L','R'):
            width=q[side+'w']
            if not width:continue
            flip=side=='R'
            x=720-width if flip else width
            y=(1097-(q['f']-14)*.195) if flip else (302+q['f']*.065)
            points=[self.pt(x+(1 if flip else -1)*i*24,y+(26 if i%2 else 0)) for i in range(5)]
            layer=Image.new('L',img.size)
            draw=ImageDraw.Draw(layer)
            for k,(a,b) in enumerate(zip(points,points[1:])):
                count=36
                for j in range(count+1):
                    u=j/count
                    px=a[0]+(b[0]-a[0])*u
                    py=a[1]+(b[1]-a[1])*u
                    rad=self.s*(.55+(.99 if not flip else 1.53)*(k+u))
                    draw.ellipse((px-rad,py-rad,px+rad,py+rad),255)
            rect=layer.getbbox()
            if rect:place(img,layer.crop(rect).filter(ImageFilter.GaussianBlur(.55*self.s)),rect[:2],'#292929')

    def frame(self,f):
        img=self.background(f)
        a=self.type[f]
        if f<=151:
            q=self.opening[f]
            self.accents(img,q)
            place(img,self.stem,self.stembox[:2],'#a5a5a5',min(1,(251-q['stem_G'])/86))
            self.text(img,'our',a['our']/100)
            for p in ('left','right'):self.text(img,p,a['title']/100)
            if f>0:self.art(img,True,q['gray_x'],q['gray_y'],q['gray_deg'],q['gray_scale'],1)
            for name in ('operates','in','two','distinct','modes'):
                self.text(img,'operate' if name=='operates' else name,a[name]/100,
                    a.get('dy_'+name,0)*self.style['title_lift'])
        if 130<=f<=585:
            tr=self.track[f]
            x,y,k,ang=[tr[t] for t in ('x','y','scale','deg')]
            if f>=157:
                # Change idle motion without scaling the large pan.
                mid=np.interp(f,[157,194,220,336,383],[650,650,808,808,514])
                drift=np.interp(f,[157,194,203,220,336,350,370,383],[0,1,0,1,1,0,0,1])
                y+=(y-mid)*(self.style['float']-1)*drift
                ang*=self.style['float']
            k*=1+(self.style['closeup']-1)*np.clip((k-1)/.65,0,1)
            self.art(img,False,x,y,ang,k,(tr['chroma_pct'] or 100)/100)
        for name in ('Fast','Automatic','Unconscious','Slow','Conscious','Effort'):
            if a[name]:
                self.text(img,name,a[name]/100)
                self.text(img,name+' dot',a[name]/100)
        return img

