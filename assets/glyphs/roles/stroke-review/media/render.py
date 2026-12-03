"""Manually specified 3D authoring studies, projected into native glyph ink.
No imported mesh, triangle wireframe, texture/density ramp or random dot field.
The forms, structural curves, material alphabets and surface dither patches
below are authored. Numerical projection and glyph contour fitting render them.
"""
from pathlib import Path
import math,json,hashlib,time,zipfile
import numpy as np
from scipy.ndimage import binary_erosion,distance_transform_edt,convolve1d
from scipy.signal import correlate2d
from PIL import Image,ImageDraw,ImageFont

OUT=Path(__file__).parent
FONT=Path('/workspace/ascii-art-archive/collections/aahub/Saitamaar.ttf')
F=ImageFont.truetype(str(FONT),16)
UI=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',12)
W,H=320,350
BG=(247,245,237);INK=(31,39,38)
PITCH=17

def ell(c,r,kind='body',rotation=0):
    a=rotation;rot=np.array([[math.cos(a),-math.sin(a),0],[math.sin(a),math.cos(a),0],[0,0,1.]])
    return {'c':np.array(c,float),'r':np.array(r,float),'rot':rot,'kind':kind}

def capsule(a,b,r,kind='body',depth=None):
    a=np.array(a,float);b=np.array(b,float);v=b-a
    # Ellipsoidal capsule sections overlap deliberately: rounded outline,
    # no construction joints are depicted.
    n=max(2,math.ceil(np.linalg.norm(v)/(r*.8)))
    return [ell(a+v*t,(r,r,depth or r),kind) for t in np.linspace(0,1,n)]

def curve(points,kind='structure',side=None):
    return {'points':np.array(points,float),'kind':kind,'side':side}

# Authoring: asymmetrical but almost round oak crown, three principal branches,
# broad roots; rim foliage and four bounded lower-crown texture patches.
def tree():
    shapes=[ell((0,1.95,0),(2.0,1.40,2.0),'leaf')]
    for c,r in [((-1.18,2.30,.55),(.82,.80,.84)),((1.14,2.15,-.60),(.84,.91,.85)),((-.3,3.03,.35),(1.10,.65,1.00)),((.5,2.93,-.65),(.98,.74,.89))]:shapes.append(ell(c,r,'leaf'))
    shapes+=capsule((0,-1.5,0),(.10,.85,0),.23,'bark',.20)
    shapes+=capsule((.07,.1,.01),(-1.03,1.58,.04),.13,'bark')
    shapes+=capsule((.08,.46,.0),(.93,1.72,-.23),.12,'bark')
    shapes+=capsule((.06,.8,.0),(.25,1.95,.8),.10,'bark')
    for a in [0,1.4,2.9,4.3,5.5]:
        shapes+=capsule((0,-1.35,0),(.75*math.cos(a),-1.78,.75*math.sin(a)),.12,'bark',.1)
    lines=[curve([[-.12,-1.35,.205],[-.08,-.6,.22],[.02,.05,.2]],'bark',1),curve([[.13,-1.1,-.2],[.12,-.4,-.2],[.17,.4,-.18]],'bark',-1)]
    patches=[(0,-1.0,-.25,1.8),(0,-.6,.18,2.5),(1,-.2,.05,1.8),(2,-.1,.1,2.5),(3,-.5,.20,2.8),(4,-.3,.08,1.6)]
    return shapes,lines,patches,[],5.9,1.0

# Cloud: stack at the left, long lower body, shallow right tail; lobe contacts
# and sparse lower-facing rim bands, not full-surface tone.
def cloud():
    shapes=[ell((-1.25,.72,.0),(.65,1.05,.70),'cloud'),ell((-.65,1.15,-.05),(.86,.86,.85),'cloud'),ell((.15,.60,.12),(1.03,.85,.93),'cloud'),ell((1.2,.05,-.1),(.92,.65,.75),'cloud'),ell((-.65,-.12,.18),(1.25,.55,.82),'cloud'),ell((.42,-.16,.0),(1.45,.49,.90),'cloud')]
    arcs=[]
    for e in shapes[:4]:
        for side in [1,-1]:
            ps=[]
            for t in np.linspace(-1.1,1.1,30):
                x=.80*math.sin(t);y=.55*math.cos(t);z=side*math.sqrt(1-x*x-y*y)
                ps.append(e['c']+e['r']*[x,y,z])
            arcs.append(curve(ps,'lobe',side))
    return shapes,arcs,[(0,-.55,-.05,2.4),(1,-.8,-.35,2.7),(2,-.8,-.40,2.9),(3,-.65,-.10,2.6),(4,-.9,-.45,2.9)],[],5.8,.35

# Frozen blast: irregular three-dimensional mound with a rising central neck,
# larger upper plume, separated ejecta and unequal overlapping side lobes.
def explosion():
    shapes=[]
    lobes=[((0,2.0,.0),(.78,.91,.75)),((-.55,1.26,-.1),(.67,.77,.65)),((.55,1.2,.1),(.72,.8,.68)),((0,.45,.0),(.95,.8,.88)),((-1.18,.1,.12),(.79,.65,.8)),((1.15,.05,-.1),(.83,.71,.78)),((-.60,-.3,.62),(.74,.65,.7)),((.45,-.35,-.65),(.88,.55,.78)),((-1.70,-.6,-.1),(.6,.48,.62)),((1.8,-.62,.25),(.54,.51,.59)),((0,-.68,.1),(1.38,.47,1.25))]
    for c,r in lobes:shapes.append(ell(c,r,'smoke'))
    lines=[]
    for a,b in [((-1.8,.8,.25),(-2.35,1.37,.30)),((1.7,.85,-.2),(2.25,1.46,-.12)),((-.68,2.72,.04),(-.9,3.16,.05)),((1.08,2.3,.4),(1.35,2.86,.45)),((-2.12,-.2,-.25),(-2.45,.18,-.35))]:lines.append(curve([a,b],'ejecta'))
    patches=[(i,-.8,-.05,2.5) for i in [0,1,2,3,4,5,6,7,9]]
    motifs=[((-1.03,.67,.72),'从'),((.16,1.25,.75),'人'),((.63,-.36,1.1),'从'),((-.16,3.1,.3),'∴'),((-1.63,2.18,.1),'､'),((1.74,1.68,.4),'ゝ')]
    # Explicit curved front/back plume rims, authored on the lobe surfaces.
    for e in shapes[:8]:
        for side in [1,-1]:
            ps=[]
            for t in np.linspace(-1.1,1.1,30):
                x=.8*math.sin(t);y=.58*math.cos(t);z=side*math.sqrt(1-x*x-y*y)
                ps.append(e['c']+e['r']*[x,y,z])
            lines.append(curve(ps,'lobe',side))
    # Re-author as a low outward blast, matching the source's broad mound.
    for e in shapes:e['c'][1]*=.62;e['r'][1]*=.62
    for line in lines:line['points'][:,1]*=.62
    motifs=[(np.array(p)*[1,.62,1],g) for p,g in motifs]
    return shapes,lines,patches,motifs,6.5,.62

# Island: explicit irregular top/bottom rings. Only shelf rim, silhouette and
# four selected descending fractures are depicted; mesh diagonals never draw.
def island():
    ring=np.array([[-2.0,.35,-.65],[-1.55,.45,-1.5],[-.30,.52,-1.7],[1.35,.42,-1.35],[2.0,.29,-.15],[1.7,.38,1.08],[.45,.48,1.48],[-1.15,.32,1.2]],float)
    lower=np.array([[-1.58,-.20,-.50],[-1.20,-.66,-1.15],[-.20,-.44,-1.3],[.98,-.28,-1.05],[1.60,-.37,-.12],[1.14,-.65,.86],[.15,-.3,1.05],[-.9,-.42,.86]],float)
    tip=np.array([.2,-2.5,.08]);vertices=np.vstack([ring,lower,[tip],[np.array([0,.43,0])]])
    faces=[]
    for i in range(8):j=(i+1)%8;faces.extend([(17,i,j),(i,8+i,8+j),(i,8+j,j),(8+i,16,8+j)])
    lines=[curve(np.vstack([ring,ring[0]]),'rock')]
    for i in [0,2,4,6]:
        end=tip if i in [2,6] else lower[i]*.55+tip*.45
        lines.append(curve([ring[i],lower[i],end],'fracture'))
    lines.append(curve([lower[7],[-.52,-.95,.67],[-.15,-1.12,.59]],'fracture'))
    # Bounded front and rear flank patches: anchored barycentric strokes.
    dots=[]
    for face_id in [2,6,10,14,18,22,26,30]:
        if face_id>=len(faces):continue
        a,b,c=vertices[list(faces[face_id])]
        for row in range(3):
            for k in range(5-row):
                u=.18+row*.11;v=.10+k*.13
                if u+v<.82:dots.append((a*u+b*v+c*(1-u-v),'.' if (k+row)%2==0 else ':'))
    return {'vertices':vertices,'faces':faces},lines,[],dots,5.9,-.55

# Hand: open palm, four splayed fingers of measured fixed lengths, bent thumb.
# Creases are manually placed on the palm/finger surfaces; no triangle creases.
def hand():
    shapes=[ell((0,-.05,0),(1.15,1.42,.30),'skin')]
    fingers=[((-1.0,.9,0),(-1.32,2.55,.02),.215),((-.40,1.05,0),(-.50,3.14,.0),.235),((.20,1.10,0),(.28,3.35,-.02),.25),((.80,.94,0),(1.05,2.98,-.02),.23)]
    for a,b,r in fingers:shapes+=capsule(a,b,r,'skin',.21)
    shapes+=capsule((-1.0,-.52,0),(-1.64,.10,.03),.29,'skin',.26)
    shapes+=capsule((-1.64,.10,.03),(-1.88,.95,.10),.255,'skin',.23)
    shapes+=capsule((0,-1.12,0),(.0,-1.86,0),.55,'skin',.28)
    lines=[curve([[-.80,.20,.23],[-.50,.51,.26],[.0,.66,.30],[.65,.56,.25]],'palm',1),curve([[-.84,-.5,.22],[-.70,-.1,.25],[-.83,.3,.22]],'palm',1),curve([[-.4,-.7,.27],[.05,-.1,.3],[.62,.1,.25]],'palm',1)]
    for a,b,r in fingers:
        a=np.array(a);b=np.array(b)
        for t in [.43,.73]:
            c=a+(b-a)*t;c[2]=.21
            lines.append(curve([c+[-r*.70,.02,0],c+[0,-.03,.01],c+[r*.7,.02,0]],'joint',1))
        c=a+(b-a)*.83;c[2]=-.215
        lines.append(curve([c+[-r*.65,-.1,0],c+[-r*.6,.20,0],c+[0,.26,-.01],c+[r*.6,.20,0],c+[r*.65,-.1,0]],'nail',-1))
    lines.append(curve([[-1.76,.28,.25],[-1.65,.19,.27],[-1.48,.20,.23]],'joint',1))
    return shapes,lines,[],[],6.0,.62

BUILDERS={'tree':tree,'cloud':cloud,'explosion':explosion,'rock-island':island,'hand':hand}
REFERENCE_CITATIONS={
 'tree':('9636c2401facd04b90778f4bfea720c3','#8, #35'),
 'cloud':('3c33aa91ad5a95d68ec09a85919643be','#22, #24'),
 'explosion':('a60392576bd5eefca3ed22d55606b85f','#85'),
 'rock-island':('3c33aa91ad5a95d68ec09a85919643be','#171, selected rectangle 1'),
 'hand':('d0b4ab5a7c00f0c7ffc3fea8b8a4e3b1','#159 (legacy resK-154)')}

ALPHABETS={
 'tree':list("/／＼|ｉノヽ⌒＿￣｀´'､,;ヾゞ"),
 'cloud':list("/／＼|ノヽ⌒＿￣｀´'､,（）()ゝ"),
 'explosion':list("/／＼|ノヽ⌒＿￣｀´'､,（）()ゝ人从"),
 'rock-island':list("/／＼|ノヽ＿￣｀´'､,─ｰ乂∨〈〉"),
 'hand':list("/／＼|ｌノヽ⌒＿￣｀´'､,（）()ｰ")}

def camera(angle):
    yaw=angle*math.pi/180;pitch=.36
    R=np.array([[math.cos(yaw),0,-math.sin(yaw)],[math.sin(yaw)*math.sin(pitch),math.cos(pitch),math.cos(yaw)*math.sin(pitch)],[math.sin(yaw)*math.cos(pitch),-math.sin(pitch),math.cos(yaw)*math.cos(pitch)]])
    return R

def project(p,R,scale,cy):
    p=np.array(p)@R.T
    return np.array([W/2+p[...,0]*scale,H/2-(p[...,1]-cy)*scale,p[...,2]]) .T if p.ndim==1 else np.stack([W/2+p[:,0]*scale,H/2-(p[:,1]-cy)*scale,p[:,2]],axis=1)

def surfaces(shapes,R,scale,cy):
    yy,xx=np.mgrid[:H,:W];q=np.stack([(xx-W/2)/scale,cy-(yy-H/2)/scale],axis=-1)
    z=np.full((H,W),-np.inf);owner=np.full((H,W),-1,int)
    for i,e in enumerate(shapes):
        C=R@e['c'];B=R@e['rot'];Q=B@np.diag(1/e['r']**2)@B.T
        d=q-C[:2];az=Q[2,2];bz=2*(d[...,0]*Q[0,2]+d[...,1]*Q[1,2]);cz=Q[0,0]*d[...,0]**2+2*Q[0,1]*d[...,0]*d[...,1]+Q[1,1]*d[...,1]**2-1
        discr=bz*bz-4*az*cz;good=discr>=0
        zz=C[2]+(-bz+np.sqrt(np.maximum(discr,0)))/(2*az)
        update=good&(zz>z);z[update]=zz[update];owner[update]=i
    return z,owner

def mesh_surface(mesh,R,scale,cy):
    v=project(mesh['vertices'],R,scale,cy);z=np.full((H,W),-np.inf)
    owner=np.full((H,W),-1,int)
    for i,face in enumerate(mesh['faces']):
        a,b,c=v[list(face)];xmin=max(0,int(min(a[0],b[0],c[0])));xmax=min(W-1,int(max(a[0],b[0],c[0]))+1);ymin=max(0,int(min(a[1],b[1],c[1])));ymax=min(H-1,int(max(a[1],b[1],c[1]))+1)
        if xmax<xmin or ymax<ymin:continue
        yy,xx=np.mgrid[ymin:ymax+1,xmin:xmax+1];den=(b[1]-c[1])*(a[0]-c[0])+(c[0]-b[0])*(a[1]-c[1])
        if abs(den)<1e-8:continue
        u=((b[1]-c[1])*(xx-c[0])+(c[0]-b[0])*(yy-c[1]))/den;w=((c[1]-a[1])*(xx-c[0])+(a[0]-c[0])*(yy-c[1]))/den;t=1-u-w
        zz=u*a[2]+w*b[2]+t*c[2];sub=z[ymin:ymax+1,xmin:xmax+1];good=(u>=0)&(w>=0)&(t>=0)&(zz>sub);sub[good]=zz[good];owner[ymin:ymax+1,xmin:xmax+1][good]=i
    return z,owner

def authored_dots(shapes,patches):
    dots=[]
    for idx,lo,hi,span in patches:
        e=shapes[idx]
        # Fixed ellipsoid chart bands: alternating ./:, sparse towards band
        # edges by deliberately omitted members. No lighting-density lookup.
        for row,lat in enumerate(np.arange(lo,hi,.15)):
            for col,a in enumerate(np.arange(-span,span,.20)):
                if row==0 and col%3!=0:continue
                if col%7==2:continue
                if row==1 and col%2:continue
                p=e['c']+e['rot']@(e['r']*np.array([math.cos(lat)*math.sin(a),math.sin(lat),math.cos(lat)*math.cos(a)]))
                if e['kind']=='leaf':g=['.',':','ヾ',"'",'.','ゞ'][col%6]
                elif e['kind']=='skin':g='.'
                else:g='.' if (row+col)%2==0 else ':'
                dots.append((p,g))
    return dots

def draw_visible_curve(mask,points,R,scale,cy,depth,side):
    if side is not None and side*R[2,2]<.05:return
    p=project(points,R,scale,cy)
    for a,b in zip(p[:-1],p[1:]):
        n=max(2,int(np.linalg.norm(b[:2]-a[:2])*2))
        for t in np.linspace(0,1,n):
            q=a*(1-t)+b*t;x=int(round(q[0]));y=int(round(q[1]))
            if 0<=x<W and 0<=y<H and q[2]>=depth[y,x]-.075:mask[y,x]=1

def glyph_templates(chars):
    out=[]
    for ch in chars:
        advance=round(F.getlength(ch));im=Image.new('L',(max(24,advance+8),PITCH),0)
        ImageDraw.Draw(im).text((4,0),ch,font=F,fill=255,anchor='la')
        a=np.array(im)>100;ys,xs=np.where(a)
        if len(xs)==0:continue
        xmin,xmax=xs.min(),xs.max();tpl=a[:,xmin:xmax+1].astype(float)
        out.append((ch,tpl,xmin-4,advance))
    return out

TEMPLATES={k:glyph_templates(v) for k,v in ALPHABETS.items()}
for subject in ('cloud','explosion','hand'):
    TEMPLATES[subject]+=glyph_templates(['⌒ヽ','ノ⌒','／￣','￣＼','ヽ_','_ノ'])
TEMPLATES['foliage']=glyph_templates(list("ヾゞﾐ彡;'､.ノヽ"))

def realize(mask,name):
    """Native glyph shape fitting to AUTHOR-SELECTED stroke geometry.
    All row baselines are shared; the visible ink, not character advance,
    determines fit. Dot fields have separate manually declared ownership.
    """
    placements=[];image=Image.new('RGB',(W,H),BG);d=ImageDraw.Draw(image)
    for row in range(H//PITCH):
        target=mask[row*PITCH:(row+1)*PITCH].astype(float)
        if target.sum()==0:continue
        dist=distance_transform_edt(target==0)
        reward=np.maximum(0,1-dist/2.3)-np.minimum(dist/4,1)*.9
        scores=[]
        for ch,tpl,offset,advance in TEMPLATES[name]:
            score=correlate2d(reward,tpl,mode='valid')[0]
            # Prefer broad contour coverage to isolated punctuation and
            # reject any glyph whose ink is mostly off the selected line.
            hits=correlate2d((dist<2).astype(float),tpl,mode='valid')[0]
            score[hits<tpl.sum()*.55]=-1e6
            score=score-.10*tpl.sum()
            scores.append(score)
        occupied=np.zeros(W,bool)
        for _ in range(55):
            maxima=[float(s.max()) for s in scores];ti=int(np.argmax(maxima))
            if maxima[ti]<1.5:break
            score=scores[ti];x=int(np.argmax(score));ch,tpl,offset,advance=TEMPLATES[name][ti];ww=tpl.shape[1]
            if occupied[max(0,x):min(W,x+ww)].any():score[x]=-1e6;continue
            d.text((x-offset,row*PITCH),ch,font=F,fill=INK,anchor='la')
            placements.append({'glyph':ch,'x':int(x-offset),'row':row,'kind':'contour'})
            occupied[max(0,x):min(W,x+ww)]=True
            # Exclude all candidates whose ink box would overlap this glyph.
            for j,(_,t,_,_) in enumerate(TEMPLATES[name]):scores[j][max(0,x-t.shape[1]+1):min(len(scores[j]),x+ww)]=-1e6
    return image,placements

def frame(name,angle,data):
    shapes,lines,patches,motifs,extent,cy=data
    scale=270/extent;R=camera(angle)
    if isinstance(shapes,dict):depth,owners=mesh_surface(shapes,R,scale,cy);dots=motifs
    else:depth,owners=surfaces(shapes,R,scale,cy);dots=authored_dots(shapes,patches)+motifs
    inside=np.isfinite(depth);mask=(inside&~binary_erosion(inside)).astype(np.uint8)
    if name in ('cloud','explosion'):
        # Depict selected lower lobe contact arcs, not every surface seam.
        for y in range(1,H-1):
            boundary=(owners[y]!=owners[y-1])&inside[y]&inside[y-1]
            for x in np.where(boundary)[0]:
                i=owners[y,x]
                c=R@shapes[i]['c'];py=cy-(y-H/2)/scale
                if py<c[1]-.05:mask[y,x]=1
    for line in lines:draw_visible_curve(mask,line['points'],R,scale,cy,depth,line['side'])
    if name=='tree':
        leaf=np.zeros((H,W),bool)
        for i,e in enumerate(shapes):
            if e['kind']=='leaf':leaf|=owners==i
        img,places=realize(mask&~leaf,name)
        canopy,cp=realize(mask&leaf,'foliage')
        a=np.array(img);b=np.array(canopy);a[np.any(b!=BG,axis=2)]=b[np.any(b!=BG,axis=2)];img=Image.fromarray(a);places+=cp
    else:img,places=realize(mask,name)
    d=ImageDraw.Draw(img)
    occupied=[]
    for p in places:occupied.append((p['x'],p['row']*PITCH,round(F.getlength(p['glyph'])),PITCH))
    for point,g in dots:
        q=project(point,R,scale,cy);x=int(round(q[0]));y=int(round(q[1]))
        glyphmask=Image.new('L',(32,17),0);ImageDraw.Draw(glyphmask).text((0,0),g,font=F,fill=255,anchor='la')
        gy=np.where(np.array(glyphmask)>100)[0];inkY=float(gy.mean()) if len(gy) else 8
        row=round((y-inkY)/PITCH);yy=row*PITCH
        if not(1<=x<W-18 and 1<=y<H-1 and 0<=yy<H-PITCH):continue
        if q[2]<depth[y,x]-.06:continue
        if not inside[min(H-1,max(0,int(yy+inkY))),x]:continue
        # In-row position: dot or colon is moved by no arbitrary sub-row
        # offset. Protect contour ink and keep surrounding whitespace.
        x-=round(F.getlength(g)/2);advance=round(F.getlength(g))
        if any(abs(yy-oy)<PITCH and x<ox+ow+2 and x+advance+2>ox for ox,oy,ow,oh in occupied):continue
        d.text((x,yy),g,font=F,fill=INK,anchor='la');places.append({'glyph':g,'x':int(x),'row':int(row),'kind':'authored-dither' if g in '.:;\'ヾゞ' else 'authored-motif'});occupied.append((x,yy,advance,PITCH))
    return img,places,int(np.where(inside)[1].max()-np.where(inside)[1].min())

def main():
    stats={}
    for name,builder in BUILDERS.items():
        folder=OUT/name;folder.mkdir(exist_ok=True);data=builder();frames=[];records=[];widths=[]
        for i in range(96):
            angle=i*3.75;im,placements,width=frame(name,angle,data);widths.append(width)
            canvas=Image.new('RGB',(640,800),BG);d=ImageDraw.Draw(canvas)
            d.text((20,16),name.replace('-',' ').upper()+' / 96-VIEW VOLUME STUDY',font=UI,fill=INK)
            d.text((20,38),f'Fixed form / yaw {angle:06.2f} degrees / authored surface marks',font=UI,fill=(92,102,96))
            canvas.paste(im.resize((640,700),Image.Resampling.NEAREST),(0,62))
            slug,post=REFERENCE_CITATIONS[name]
            d.text((20,768),'Reference: https://aahub.org/mlt/'+slug,font=UI,fill=(62,72,66))
            d.text((20,786),post+' / interpretation, not a reconstruction',font=UI,fill=(62,72,66))
            frames.append(canvas);records.append({'angle':angle,'placements':placements,'projected_width_px':width})
            if i%12==0:canvas.save(folder/f'view-{i:03d}.png')
            if i%24==0:print(name,i,flush=True)
        frames[0].save(OUT/f'{name}.gif',save_all=True,append_images=frames[1:],duration=[80,80,90]*32,loop=0,disposal=2,optimize=True)
        (folder/'frames.json').write_text(json.dumps(records,ensure_ascii=False))
        sheet=Image.new('RGB',(1280,800),BG)
        for j,i in enumerate(range(0,96,12)):
            a=frames[i].resize((320,400),Image.Resampling.NEAREST);sheet.paste(a,((j%4)*320,(j//4)*400))
        sheet.save(folder/'views.png')
        stats[name]={'frames':96,'directions':96,'yaw_step_degrees':3.75,'duration_ms':8000,'projected_width_min':min(widths),'projected_width_max':max(widths),'bytes':(OUT/f'{name}.gif').stat().st_size}
    (OUT/'stats.json').write_text(json.dumps(stats,indent=2));print(stats)

if __name__=='__main__':main()
