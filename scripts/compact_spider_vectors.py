"""Reference-fitted jumping spider: jointed limbs, reflective eyes and fur strokes.

The strand fields describe fur growing along anatomical components; they are
not pixel tiles or traced colour regions. Random seeds make the drawing stable.
"""
from pathlib import Path
import hashlib,html,math,random
import numpy as np
import cv2
from PIL import Image
from compact_layered_food_vectors import radial,path
ROOT=Path(__file__).resolve().parent.parent

def number(x):return f'{x:.1f}'.rstrip('0').rstrip('.')
def strand(x,y,dx,dy):
 return f'M{number(x)} {number(y)}q{number(dx*.6)} {number(dy*.35)} {number(dx)} {number(dy)}'

def rebuild(title):
 from detailed_vectors import contour
 reference=np.array(Image.open(ROOT/'png/jumping-spider.png').convert('RGBA'))
 luminance=cv2.cvtColor(reference[:,:,:3],cv2.COLOR_RGB2GRAY).astype(float)
 fine=cv2.GaussianBlur(luminance,(0,0),.35)-cv2.GaussianBlur(luminance,(0,0),1.3)
 dx=cv2.Sobel(fine,cv2.CV_64F,1,0);dy=cv2.Sobel(fine,cv2.CV_64F,0,1)
 hair_angle=.5*np.arctan2(2*cv2.GaussianBlur(dx*dy,(0,0),.8),cv2.GaussianBlur(dx*dx-dy*dy,(0,0),.8))+math.pi/2
 def guided_direction(x,y,fallback):
  ix=int(np.clip(round(x),0,191));iy=int(np.clip(round(y),0,191))
  direction=float(hair_angle[iy,ix])
  if math.cos(direction-fallback)<0:direction+=math.pi
  return direction
 silhouette=contour(cv2.GaussianBlur(reference[:,:,3].astype(float),(0,0),.35)>64,1,smooth=.18,minimum=1.5)
 core_silhouette=contour(cv2.GaussianBlur(reference[:,:,3].astype(float),(0,0),.35)>140,1,smooth=.18,minimum=1.5)
 body='M34 81C43 60 66 55 87 55C107 54 120 72 118 97C112 121 86 131 62 123C42 120 27 104 34 81Z'
 head='M64 72C69 53 95 44 118 45C142 43 165 53 162 75C160 96 140 108 120 110C95 115 66 102 62 85Z'
 legs=[
 ('M42 97C34 94 27 110 22 121L10 143Q5 152 13 147C24 137 29 119 40 108Z',[(34,106),(27,120),(19,135)],7),
 ('M43 91C32 87 29 102 31 120C25 138 32 156 42 160Q51 164 47 151L42 131L44 112L51 100Z',[(38,103),(37,121),(37,139),(42,151)],10),
 ('M58 98C47 93 46 108 51 121L59 142C62 152 76 163 88 167Q96 170 90 159L76 140L70 116C67 103 63 99 58 98Z',[(56,108),(61,122),(68,139),(79,154)],12),
 ('M150 101C153 90 159 88 165 98C174 109 178 126 179 142L175 157Q172 165 169 157L167 138L160 122L152 111Z',[(158,100),(165,115),(172,132),(173,147)],11),
 ('M144 120C152 122 155 130 151 140C148 148 139 159 134 156Q128 154 136 142L137 129Z',[(145,128),(144,138),(137,148)],8),
 ('M139 102C143 103 147 111 145 117L132 122L130 111Z',[(139,108),(138,115)],8)]
 palps=[('M94 103C86 103 86 112 92 121C97 130 104 137 109 135C115 134 113 126 108 118C103 109 99 103 94 103Z',[(96,110),(103,121)],9),('M140 99C148 100 147 110 141 119C135 129 129 135 124 132C119 129 124 119 130 110C134 103 137 99 140 99Z',[(138,106),(133,118)],9)]
 defs=radial('fur','#201c23','#211e21','#100f10',cx='.35',cy='.25',r='.72')+radial('face','#302c31','#242225','#141416',r='.75')+radial('leg','#454044','#211f23','#111115',r='.72')+radial('rim','#e1cbae','#8c7050','#3a2a19',r='.74')+radial('eye','#252d40','#030608','#090a05',cx='.44',cy='.26',r='.67')+radial('green','#82c04c','#20845c','#07362a',cx='.37',cy='.2',r='.75')
 defs+='<linearGradient id="cheek-light" gradientUnits="userSpaceOnUse" x1="151" y1="0" x2="142" y2="0"><stop stop-color="#cfb296" stop-opacity=".8"/><stop offset=".5" stop-color="#b09a83" stop-opacity=".45"/><stop offset="1" stop-color="#736157" stop-opacity="0"/></linearGradient><linearGradient id="back-rim-light" gradientUnits="userSpaceOnUse" x1="33" y1="0" x2="55" y2="0"><stop stop-color="#b49b86" stop-opacity=".8"/><stop offset="1" stop-color="#736157" stop-opacity="0"/></linearGradient>'
 defs+='<radialGradient id="limb-volume" cx=".43" cy=".35" r=".7"><stop stop-color="#08090c" stop-opacity="0"/><stop offset=".45" stop-color="#08090c" stop-opacity=".05"/><stop offset=".8" stop-color="#08090c" stop-opacity=".55"/><stop offset="1" stop-color="#08090c" stop-opacity=".8"/></radialGradient>'
 defs+='<filter id="fur-grain" x="-2%" y="-2%" width="104%" height="104%"><feTurbulence type="fractalNoise" baseFrequency=".7 .25" numOctaves="2" seed="17" result="grain"/><feColorMatrix in="grain" type="saturate" values="0"/><feComposite in2="SourceGraphic" operator="in"/><feBlend in2="SourceGraphic" mode="soft-light"/></filter>'
 defs+='<filter id="fur-softness" x="-5%" y="-5%" width="110%" height="110%"><feGaussianBlur stdDeviation=".18"/></filter><clipPath id="below-tuft"><path d="M0 43H192V192H0Z"/></clipPath><radialGradient id="collar-shine"><stop stop-color="#d2c0b1" stop-opacity=".45"/><stop offset=".6" stop-color="#b7ada3" stop-opacity=".3"/><stop offset="1" stop-color="#555" stop-opacity="0"/></radialGradient>'
 defs+='<linearGradient id="iridescence"><stop stop-color="#12536b"/><stop offset=".28" stop-color="#269965"/><stop offset=".5" stop-color="#70ae3f"/><stop offset=".7" stop-color="#1b875c"/><stop offset="1" stop-color="#0d3844"/></linearGradient><filter id="metal-grain" x="-2%" y="-2%" width="104%" height="104%"><feTurbulence type="fractalNoise" baseFrequency="1.1" numOctaves="2" seed="23"/><feColorMatrix type="saturate" values="0"/><feComposite in2="SourceGraphic" operator="in"/><feBlend in2="SourceGraphic" mode="soft-light"/></filter>'
 defs+='<radialGradient id="sky" cx=".45" cy=".25" r=".6"><stop stop-color="#647e9d" stop-opacity=".65"/><stop offset=".58" stop-color="#415875" stop-opacity=".28"/><stop offset="1" stop-color="#183250" stop-opacity="0"/></radialGradient><radialGradient id="metal-shine"><stop stop-color="#e6ed84" stop-opacity=".8"/><stop offset="1" stop-color="#47a846" stop-opacity="0"/></radialGradient>'
 defs+=f'<filter id="outline-softness" x="-2%" y="-2%" width="104%" height="104%"><feGaussianBlur stdDeviation=".35"/></filter><mask id="reference-outline" maskUnits="userSpaceOnUse" x="8" y="8" width="176" height="176"><path d="{silhouette}" fill="white" fill-rule="evenodd" opacity=".35" filter="url(#outline-softness)"/><path d="{core_silhouette}" fill="white" fill-rule="evenodd" filter="url(#outline-softness)"/></mask><clipPath id="body-fur"><path d="{body}"/></clipPath><clipPath id="face-fur"><path d="{head}"/></clipPath>'
 parts='<g filter="url(#fur-grain)">'+path(body,'fur')+path(body,'back-rim-light')
 for index,(d,points,width) in enumerate(legs+palps):
  x0,y0=points[0];x1,y1=points[-1]
  defs+=f'<linearGradient id="limb-shade-{index}" gradientUnits="userSpaceOnUse" x1="{x0}" y1="{y0}" x2="{x1}" y2="{y1}"><stop stop-color="#514641"/><stop offset=".18" stop-color="#242127"/><stop offset=".38" stop-color="#4d4545"/><stop offset=".48" stop-color="#554c49"/><stop offset=".65" stop-color="#29262c"/><stop offset=".77" stop-color="#4e4444"/><stop offset="1" stop-color="#17161c"/></linearGradient>'
  if index<len(legs):parts+=path(d,f'limb-shade-{index}')+path(d,'limb-volume')
 parts+=path(head,'face')+path(head,'cheek-light')+'</g>'
 # Fur on the body and head follows the broad outward growth direction.
 rng=random.Random(871);colours=['#ad9d8d','#625b55','#343236','#18181c'];groups=[[],[],[],[]]
 for key,cx,cy,rx,ry,count in [('body-fur',66,90,37,34,100),('face-fur',111,76,51,31,300)]:
  local=[[],[],[],[]]
  for i in range(count):
   a=rng.uniform(0,math.tau);r=math.sqrt(rng.uniform(.1,1));x=cx+math.cos(a)*rx*r;y=cy+math.sin(a)*ry*r
   length=rng.uniform(2.2,5.5);direction=math.atan2((y-cy)/ry,(x-cx)/rx)
   if key=='face-fur':
    eye_x=100 if x<116 else 131;eye_y=75 if x<116 else 71
    direction=math.atan2(y-eye_y,x-eye_x)+.15
   direction=guided_direction(x,y,direction)
   local[i%4].append(strand(x,y,math.cos(direction)*length,math.sin(direction)*length))
  parts+=f'<g clip-path="url(#{key})" fill="none" stroke-linecap="round" stroke-width=".28" filter="url(#fur-softness)">'
  for c,ds in zip(colours,local):parts+=f'<path d="{"".join(ds)}" stroke="{c}" opacity=".85"/>'
  parts+='</g>'
 # Swept back-body hairs describe its pale upper-left rim.
 for i in range(40):
  a=rng.uniform(3.0,4.8);x=66+math.cos(a)*32;y=90+math.sin(a)*30
  groups[i%4].append(strand(x,y,math.cos(a-.35)*rng.uniform(3,6),math.sin(a-.35)*rng.uniform(3,6)))
 # Selected outline hairs preserve the soft silhouette and the swept forehead tuft.
 for i in range(40):
  a=rng.uniform(math.pi,math.tau);x=109+math.cos(a)*45;y=76+math.sin(a)*30
  dx=math.cos(a)*rng.uniform(1.3,4.5);dy=math.sin(a)*rng.uniform(1.3,4.5)
  groups[i%4].append(strand(x,y,dx,dy))
 for i in range(25):
  x=rng.uniform(98,112);y=rng.uniform(44,49);groups[i%4].append(strand(x,y,rng.uniform(-5,1),rng.uniform(-14,-4)))
 # Sparse soft edge strands follow the anatomical silhouette; only alpha
 # geometry guides their placement, with no sampled reference colours.
 contours,_=cv2.findContours((reference[:,:,3]>140).astype('uint8'),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)
 for edge in contours:
  pts=edge[:,0,:]
  for k in range(0,len(pts),5):
   x,y=pts[k].astype(float);before=pts[(k-2)%len(pts)];after=pts[(k+2)%len(pts)]
   tangent=math.atan2(after[1]-before[1],after[0]-before[0]);normal=tangent-math.pi/2
   probe_x=int(np.clip(x+math.cos(normal)*3,0,191));probe_y=int(np.clip(y+math.sin(normal)*3,0,191))
   if reference[probe_y,probe_x,3]>140:normal+=math.pi
   groups[0].append(strand(x-math.cos(normal)*1.8,y-math.sin(normal)*1.8,math.cos(normal)*2.6+math.cos(tangent)*1.2,math.sin(normal)*2.6+math.sin(tangent)*1.2))
 # Metallic chelicerae sit behind the two short pedipalps.
 parts+='<g filter="url(#metal-grain)">'+path('M101 98Q107 91 116 98L115 119Q105 112 101 98Z','iridescence')+path('M119 96Q125 91 132 97L122 118Q119 108 119 96Z','iridescence')+'</g><path d="M105 98q4 -2 7 2M123 97q3 -1 5 1" fill="none" stroke="#a3b761" stroke-width=".7" opacity=".6" filter="url(#fur-softness)"/>'
 # Limb hairs and pale joint bands are authored along each limb's centreline.
 for index,(d,points,width) in enumerate(legs+palps):
  defs+=f'<clipPath id="limb-{index}"><path d="{d}"/></clipPath>'
  if index>=len(legs):parts+='<g filter="url(#fur-grain)">'+path(d,f'limb-shade-{index}')+path(d,'limb-volume')+'</g>'
  # Spread the strands continuously along each segment, rather than in
  # isolated patches at its joints. The edge hairs give each limb volume.
  for start,end in zip(points,points[1:]):
   angle=math.atan2(end[1]-start[1],end[0]-start[0]);nx,ny=-math.sin(angle),math.cos(angle)
   for i in range(15):
    t=rng.random();side=rng.uniform(-.65,.65)*width
    xx=start[0]+(end[0]-start[0])*t+nx*side;yy=start[1]+(end[1]-start[1])*t+ny*side
    direction=guided_direction(xx,yy,angle);length=rng.uniform(2,4)
    groups[i%4].append(strand(xx,yy,math.cos(direction)*length,math.sin(direction)*length))
  for j,(x,y) in enumerate(points):
   before=points[max(0,j-1)];after=points[min(len(points)-1,j+1)];angle=math.atan2(after[1]-before[1],after[0]-before[0]);nx,ny=-math.sin(angle),math.cos(angle)
   for i in range(8):
    side=rng.uniform(-.42,.42)*width;along=rng.uniform(-4,4);xx=x+nx*side+math.cos(angle)*along;yy=y+ny*side+math.sin(angle)*along
    groups[i%4].append(strand(xx,yy,nx*rng.uniform(-1.3,1.3)+math.cos(angle)*2.4,ny*rng.uniform(-1.3,1.3)+math.sin(angle)*2.4))
   if j%2==0:
    parts+=f'<g clip-path="url(#limb-{index})"><ellipse cx="{x}" cy="{y}" rx="{width*.85}" ry="3.5" transform="rotate({math.degrees(angle)+90:.1f} {x} {y})" fill="url(#collar-shine)"/></g>'
   # Bright crosswise hairs define the reference's cream joint collars.
   if j%2==0:
    for i in range(7):
     side=(i-3)*width/7;xx=x+nx*side;yy=y+ny*side
     groups[0].append(strand(xx,yy,math.cos(angle)*rng.uniform(1,2.5),math.sin(angle)*rng.uniform(1,2.5)))
 parts+='<g fill="none" stroke-linecap="round" stroke-width=".26" filter="url(#fur-softness)">'
 for c,ds in zip(colours,groups):parts+=f'<path d="{"".join(ds)}" stroke="{c}" opacity=".75"/>'
 parts+='</g>'
 from spider_fur_vectors import fitted_fur
 parts+=fitted_fur(ROOT)
 # The reflective principal eyes and smaller lateral eyes are asymmetrical.
 for x,y,rx,ry in [(77,76,7,8),(100,75,15.4,14.6),(131,71,13.4,14),(149,66,5.2,7)]:
  parts+=f'<ellipse cx="{x}" cy="{y}" rx="{rx+2.2}" ry="{ry+2.2}" fill="none" stroke="#a89c91" stroke-width="1.4" opacity=".35" filter="url(#fur-softness)"/>'
  annulus=[[],[]]
  for i in range(140 if rx>10 else 36):
   angle=i*math.tau/(140 if rx>10 else 36)+rng.uniform(-.025,.025)
   xx=x+math.cos(angle)*(rx+1.7);yy=y+math.sin(angle)*(ry+1.7)
   length=rng.uniform(2,4.5)
   annulus[i%2].append(strand(xx,yy,math.cos(angle)*length,math.sin(angle)*length))
  parts+='<g fill="none" stroke-width=".22" stroke-linecap="round" filter="url(#fur-softness)">'
  for colour,ds in zip(['#a99c92','#c7b7aa'],annulus):parts+=f'<path d="{"".join(ds)}" stroke="{colour}" opacity=".85"/>'
  parts+='</g>'
  parts+=f'<ellipse cx="{x}" cy="{y}" rx="{rx+.7}" ry="{ry+.7}" fill="url(#rim)"/><ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="url(#eye)"/><ellipse cx="{x}" cy="{y}" rx="{rx-.7}" ry="{ry-.7}" fill="url(#sky)"/>'
  parts+=f'<ellipse cx="{x+rx*.3}" cy="{y-ry*.52}" rx="{rx*.14}" ry="{ry*.13}" fill="#f4f9ff"/><circle cx="{x-rx*.43}" cy="{y-ry*.23}" r="{rx*.11}" fill="#fff4d6"/>'
  if rx>10:
   parts+=f'<path d="M{x-rx*.82} {y+ry*.2}Q{x-rx*.4} {y-ry*.05} {x} {y+ry*.16}T{x+rx*.82} {y+ry*.28}Q{x+rx*.65} {y+ry*.85} {x} {y+ry*.9}Q{x-rx*.65} {y+ry*.85} {x-rx*.82} {y+ry*.2}Z" fill="#080b06" opacity=".9"/>'
   parts+=f'<path d="M{x-rx*.77} {y+ry*.32}Q{x-rx*.7} {y+ry*.75} {x-rx*.15} {y+ry*.82}" fill="none" stroke="#755023" stroke-width=".65" opacity=".7" filter="url(#fur-softness)"/>'
 svg='<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192" role="img" aria-label="'+html.escape(title,quote=True)+'"><defs>'+defs+'</defs><g mask="url(#reference-outline)"><g clip-path="url(#below-tuft)"><path d="'+silhouette+'" fill="url(#leg)" fill-rule="evenodd"/></g><g>'+parts+'</g></g></svg>\n'
 source=ROOT/'sources/jumping-spider.png'
 return svg,{'source':'sources/jumping-spider.png','sourceSha256':hashlib.sha256(source.read_bytes()).hexdigest(),'strategy':'component-authored-reference-fitted-jumping-spider-with-native-fur-strands-reflective-eyes-and-metallic-chelicerae','fidelityNote':'Photographic fur uses anatomical strands plus a bounded set of reference-fitted hair centrelines in an authored warm-grey material; no raster embedding, sampled colour tiles or filled colour-fragment tracing.'}
