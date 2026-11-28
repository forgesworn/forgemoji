"""A smiling bee and layered garden flowers with fitted component contours."""
from pathlib import Path
import hashlib,html,math
from compact_layered_food_vectors import radial,linear,path
from compact_food_vectors import edge_filter
ROOT=Path(__file__).resolve().parent.parent

def greens():
 return radial('green','#83c52c','#419909','#215803',r='.72')+linear('stem',[('0','#6aac20'),('.4','#439315'),('1','#296708')],'0','0','1','0')+edge_filter('leaf-edge','#205205','.55','1.6')
def leaves(left,right):
 return path(left,'green','leaf-edge')+path(right,'green','leaf-edge')

def bee():
 body='M105 92C129 90 150 113 156 139L163 162C162 170 145 169 134 167C109 166 82 149 65 128Z'
 wing='M108 88C111 71 126 42 141 36C157 29 171 35 173 48C179 73 158 94 132 99Z'
 defs=radial('gold','#fff882','#ffda25','#d98e02',r='.7')+radial('brown','#74471e','#3b210a','#1c1005',r='.75')+edge_filter('gold-edge','#b36e00','.62','3')+edge_filter('brown-edge','#1c0c01','.55','1.1')+radial('wing','#ddf5ff','#b5dfef','#70a2bb',r='.65')+edge_filter('wing-edge','#699fbb','.55','2.7')+radial('eye','#6a4b21','#251602','#090700',r='.7')+radial('tongue','#fb614d','#dd281f','#961108',r='.7')+f'<clipPath id="body-clip"><path d="{body}"/></clipPath>'
 defs+='<radialGradient id="shine"><stop stop-color="#fff7c5" stop-opacity=".85"/><stop offset="1" stop-color="#ffeaae" stop-opacity="0"/></radialGradient>'
 parts=path(wing,'wing','wing-edge')+'<path d="M113 91Q137 75 156 52" fill="none" stroke="#75b2cd" stroke-width="1.3" opacity=".3"/>'
 parts+=path('M132 151L159 153L163 163Q165 171 154 169L142 167Z','brown','brown-edge')+path(body,'gold','gold-edge')+'<g clip-path="url(#body-clip)">'
 for d in ['M98 84C118 94 129 114 115 135C102 155 78 153 72 145L62 131C90 135 111 122 106 102Z','M125 93C148 106 156 124 144 144C136 157 123 165 112 166L93 158C124 157 144 127 136 111Z']:
  parts+=path(d,'brown','brown-edge')
 parts+='</g>'+path('M148 151L161 162Q165 170 154 168L143 166Z','brown','brown-edge')
 for d in ['M61 134C54 136 47 144 48 153C50 163 57 159 59 151L67 141Z','M75 144C70 150 67 169 70 173Q77 180 79 171L79 153Z','M94 154C88 161 93 177 103 180Q116 184 109 173L102 156Z']:
  parts+=path(d,'brown','brown-edge')
 parts+='<path d="M63 50C61 28 49 18 41 22M79 49C84 27 96 15 105 17" fill="none" stroke="#3c240f" stroke-width="5" stroke-linecap="round"/><path d="M62 43Q57 25 48 22M82 41Q89 24 98 20" fill="none" stroke="#89633d" stroke-width="1.3" opacity=".7"/>'
 parts+='<ellipse cx="42" cy="22" rx="9" ry="8" fill="url(#brown)"/><ellipse cx="105" cy="17" rx="9" ry="7.8" fill="url(#brown)"/><ellipse cx="64" cy="92" rx="47" ry="46" fill="url(#gold)" filter="url(#gold-edge)"/>'
 for x,y in [(41,86),(83,88)]:
  parts+=f'<ellipse cx="{x}" cy="{y}" rx="7" ry="10" fill="url(#eye)"/><ellipse cx="{x-1}" cy="{y-4}" rx="2.2" ry="3" fill="url(#shine)"/>'
 parts+=path('M47 104Q62 109 73 104Q76 102 74 108C72 118 67 122 60 121C52 119 49 114 47 108Q45 102 47 104Z','eye')+path('M53 116C54 111 66 110 69 115Q66 121 60 120Q56 120 53 116Z','tongue')
 return defs,parts

def rose():
 defs=greens()+radial('red','#ff4c65','#ef102f','#97021e',cx='.3',cy='.15',r='.72')+radial('fold','#ff6980','#e61a39','#81051c',cx='.3',cy='.15',r='.65')+radial('core','#fb2d48','#d10524','#710717',r='.68')+radial('front-red','#ff405a','#e71031','#99071f',cx='.27',cy='.38',r='.72')+edge_filter('petal-edge','#8b031c','.45','1.5')
 parts=path('M83 126C95 142 89 157 82 176Q81 182 91 182C102 157 106 145 99 126Z','stem')
 parts+=leaves('M24 121C39 112 67 120 79 134C83 141 80 153 73 156C50 164 33 145 24 126Q20 121 24 121Z','M105 134C123 119 151 125 163 126Q168 126 163 132C147 154 123 165 104 155Z')
 parts+='<path d="M32 124C53 130 73 142 86 163M158 129C136 137 116 149 99 167" fill="none" stroke="#5fa524" stroke-width="1.3" opacity=".5"/>'
 rear=['M69 25C76 5 107 3 122 24L130 48L70 49Z','M63 64C35 62 34 37 48 22C57 13 75 19 86 23L101 54Z','M109 28C127 16 150 21 160 36C168 48 164 60 154 66L120 66Z','M50 41C27 35 12 48 28 64C43 80 38 102 55 123L75 119L71 63Z','M144 58C169 49 178 66 160 77C146 86 152 119 124 132L106 132L119 80Z']
 for d in rear:parts+=path(d,'red','petal-edge')
 parts+=path('M45 58C64 50 93 48 125 55C145 65 143 96 133 116C125 135 109 138 91 137C70 139 49 125 45 107Z','red','petal-edge')
 parts+=path('M30 46C50 35 68 56 94 72C101 78 91 100 84 116C84 92 67 81 52 72C38 64 26 59 30 46Z','fold','petal-edge')
 parts+=path('M40 65C64 70 85 86 95 106Q101 127 96 135C79 141 55 134 46 121C35 106 46 89 40 65Z','front-red','petal-edge')
 parts+=path('M96 133C95 104 116 85 140 78L156 71C151 94 148 115 131 126C118 135 108 138 96 136Z','front-red','petal-edge')
 parts+=path('M65 42C66 25 82 27 96 33C115 23 131 30 136 43C145 60 128 74 110 75C90 77 71 60 65 42Z','core','petal-edge')
 parts+=path('M64 43C68 32 84 30 96 30C119 29 129 40 119 52C105 64 88 62 74 54Q63 50 64 43Z','fold','petal-edge')
 parts+=path('M74 44C73 29 112 28 117 42C122 56 93 67 74 50Q68 44 74 44Z','core')
 parts+=path('M73 45C85 56 103 61 117 50C126 42 132 38 127 32C140 40 140 56 128 64C109 77 83 61 73 45Z','fold','petal-edge')
 parts+=path('M84 42C84 31 105 31 110 40C112 48 105 51 96 50C94 47 104 46 105 43Q103 36 93 38Q87 38 89 44Z','fold')
 parts+=path('M87 44Q96 41 103 46Q97 51 91 47Z','core')
 return defs,parts

def sunflower():
 defs=greens()+radial('petal','#ffe75a','#ffc20b','#da8100',cx='.35',cy='.2',r='.76')+edge_filter('petal-edge','#ca7b02','.45','1.4')+radial('disc','#ba7834','#97521f','#61300d',r='.7')+radial('seed','#b47739','#884818','#5a2b0c',r='.68')+radial('centre','#8b4b19','#63300e','#442207',r='.7')+radial('inner-seed','#8b5022','#65310f','#422009',r='.68')+edge_filter('disc-edge','#582503','.7','1.7')
 defs+='<clipPath id="flower-margin"><rect x="8" y="8" width="176" height="176"/></clipPath><clipPath id="disc-clip"><circle cx="96" cy="78" r="35"/></clipPath><ellipse id="seed-dot" rx="2.2" ry="2.5" fill="url(#seed)"/><ellipse id="seed-inner" rx="2.2" ry="2.5" fill="url(#inner-seed)"/>'
 parts=path('M90 117L103 117L101 178Q102 182 96 182Q88 183 89 177Z','stem')
 parts+=leaves('M35 142C52 131 76 141 90 161C80 175 61 172 49 160Q38 150 33 148Q29 145 35 142Z','M104 161C117 143 140 139 153 146Q160 148 154 152C143 163 120 184 104 165Z')
 parts+='<path d="M38 145Q69 147 91 171M151 149Q125 154 101 173" fill="none" stroke="#6aae25" stroke-width="1.2" opacity=".5"/>'
 parts+='<g clip-path="url(#flower-margin)">'
 petal='M0 25C-12 22-14 5-12-13C-11-30 1-30 9-17C17-3 15 21 0 25Z'
 for i in range(12):
  a=i*30;t=math.radians(a);x=96+math.sin(t)*46;y=78-math.cos(t)*46
  parts+=f'<g transform="translate({x:.2f} {y:.2f}) rotate({a})">'+path(petal,'petal','petal-edge')+'</g>'
 parts+='</g><circle cx="96" cy="78" r="36.5" fill="url(#disc)" filter="url(#disc-edge)"/><circle cx="96" cy="78" r="22" fill="url(#centre)"/><g clip-path="url(#disc-clip)">'
 for i in range(112):
  t=i*2.39996;r=math.sqrt((i+.5)/112)*33;x=96+math.cos(t)*r;y=78+math.sin(t)*r
  parts+=f'<use href="#{"seed-inner" if r<22 else "seed-dot"}" transform="translate({x:.2f} {y:.2f}) rotate({math.degrees(t)%180:.1f})" opacity="{.8 if r<22 else .9}"/>'
 parts+='</g>'
 # Filters on translated petals use local bounds, without touching the margin.
 defs=defs.replace('<filter id="petal-edge" x="0" y="0" width="192" height="192"','<filter id="petal-edge" x="-24" y="-36" width="48" height="72"')
 return defs,parts

def rebuild(slug,title):
 defs,parts={'bee':bee,'rose':rose,'sunflower':sunflower}[slug]()
 svg='<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192" role="img" aria-label="'+html.escape(title,quote=True)+'"><defs>'+defs+'</defs>'+parts+'</svg>\n'
 source=ROOT/'png'/f'{slug}.png'
 return svg,{'source':f'png/{slug}.png','sourceSha256':hashlib.sha256(source.read_bytes()).hexdigest(),'strategy':f'component-authored-reference-fitted-{slug}-with-layered-material-gradients'}
