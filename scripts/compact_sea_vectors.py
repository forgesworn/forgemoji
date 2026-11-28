"""Octopus curls, turtle shell cells and whale profile as native components."""
from pathlib import Path
import hashlib,html
from compact_layered_food_vectors import radial,linear,path
from compact_food_vectors import edge_filter
ROOT=Path(__file__).resolve().parent.parent

def face_defs():
 return radial('eye','#605442','#171510','#030504',r='.7')+radial('tongue','#ff5c58','#e52c35','#950918',r='.72')+linear('mouth',[('0','#250709'),('.55','#440706'),('1','#861018')])+'<radialGradient id="shine"><stop stop-color="#fffdf4" stop-opacity=".8"/><stop offset="1" stop-color="#ffe6cb" stop-opacity="0"/></radialGradient>'
def eyes(points,rx=8,ry=12):
 return ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="url(#eye)"/><ellipse cx="{x-1.2}" cy="{y-5}" rx="2.4" ry="3.4" fill="url(#shine)"/>' for x,y in points)

def octopus():
 defs=face_defs()+radial('red','#ff8d91','#f63c46','#ae1127',cx='.42',cy='.27',r='.65')+radial('arm','#ff8588','#f64250','#b51629',cx='.43',cy='.25',r='.73')+edge_filter('arm-edge','#ab0b25','.55','2.6')
 # Six visible arms retain the reference's raised outer tips and lower curls.
 arms=['M61 122C46 127 35 126 33 113C30 99 16 101 12 109C9 116 17 122 20 114C22 114 21 129 27 138C38 151 60 139 71 128Z','M132 123C147 127 157 126 161 113C165 99 177 100 181 109C184 118 177 123 173 115C170 115 172 130 164 139C154 150 135 140 124 130Z','M62 126C51 147 29 149 17 139C10 134 10 142 13 151C18 165 39 170 57 162C71 157 80 140 83 127Z','M131 126C141 145 160 150 173 140C180 134 182 140 179 150C174 165 154 170 136 162C122 156 115 140 112 127Z','M76 119C78 140 66 158 55 161C47 164 49 177 59 177C80 180 98 145 96 122Z','M113 119C111 141 122 158 132 163C140 169 134 179 124 177C105 177 93 145 96 122Z']
 defs+='<radialGradient id="head-rim" cx=".5" cy=".5" r=".5"><stop offset=".72" stop-color="#940c21" stop-opacity="0"/><stop offset=".9" stop-color="#940c21" stop-opacity=".13"/><stop offset="1" stop-color="#940c21" stop-opacity=".6"/></radialGradient>'
 parts=path('M77 119C88 123 104 123 113 119L113 140C107 141 103 148 100 156Q96 159 92 156C89 148 84 142 77 140Z','red')
 for d in arms:parts+=path(d,'arm','arm-edge')
 parts+='<ellipse cx="96" cy="76" rx="59.5" ry="62.5" fill="url(#red)"/><ellipse cx="96" cy="76" rx="59.5" ry="62.5" fill="url(#head-rim)"/>'
 # Foreground curls cover the lower head edge and blend the body into its arms.
 for d in arms[4:]:parts+=path(d,'arm','arm-edge')
 parts+=eyes([(68,84),(124,84)])+path('M82 99Q96 105 109 99Q112 97 111 103C109 114 102 119 96 118C88 117 84 111 82 104Q79 97 82 99Z','mouth')+path('M87 113C89 107 102 106 106 111Q101 118 96 118Q90 117 87 113Z','tongue')
 return defs,parts

def turtle():
 shell='M67 111C66 80 79 48 101 36C123 24 150 36 164 61C174 81 176 103 173 113Q120 140 67 111Z'
 defs=face_defs()+radial('green','#cbe657','#90bd27','#4b770d',r='.73')+radial('leg','#b9d749','#91b729','#537e12',r='.75')+radial('rim','#a1ca3a','#689927','#346710',r='.72')+'<radialGradient id="cell" gradientUnits="userSpaceOnUse" cx="105" cy="57" r="87"><stop stop-color="#7eb342"/><stop offset=".5" stop-color="#3c7821"/><stop offset="1" stop-color="#22520f"/></radialGradient>'+edge_filter('green-edge','#477108','.55','2.4')+edge_filter('cell-edge','#315d15','.55','2.6')+f'<clipPath id="shell-clip"><path d="{shell}"/></clipPath>'
 parts=path('M29 116C23 127 21 145 31 151C45 157 51 147 51 132L56 117Z','leg','green-edge')+path('M138 117C135 132 141 149 156 152C168 155 176 149 174 141L161 114Z','leg','green-edge')
 parts+=path('M73 111C84 100 152 101 172 114L174 124C167 140 86 143 72 127Z','leg','green-edge')
 parts+=path(shell,'rim','green-edge')+'<g clip-path="url(#shell-clip)">'
 cells=['M102 35Q120 26 132 35L137 44Q119 51 101 46L97 39Z','M100 49L116 54L115 77Q97 86 86 80L78 59Z','M122 53Q139 46 145 51L155 69Q155 73 146 77L125 80Q122 79 121 72Z','M151 47Q168 62 171 77L160 76Q159 60 151 47Z','M86 85L99 80Q111 82 114 89L111 115Q91 121 76 109L73 96Z','M121 86L139 83Q148 80 155 80L158 111Q143 119 121 117Z','M163 81L178 76L180 111L164 116Z']
 for d in cells:parts+=path(d,'cell','cell-edge',extra=' stroke="url(#cell)" stroke-width="1.5" stroke-linejoin="round"')
 parts+='</g>'+path('M67 107C98 121 143 123 173 107Q184 107 181 115C180 126 151 131 123 130C99 130 74 121 68 116Z','rim','green-edge')
 parts+=path('M90 116C82 129 83 149 93 156C104 165 122 159 122 150L116 122Z','leg','green-edge')
 parts+='<ellipse cx="53" cy="84" rx="42.5" ry="41.5" fill="url(#green)" filter="url(#green-edge)"/>'+eyes([(28,78),(75,78)],6.4,10)
 parts+=path('M37 94Q53 99 63 94Q66 92 65 98C62 109 56 113 50 112C43 111 39 105 37 99Q35 93 37 94Z','mouth')+path('M40 107C45 99 58 98 62 104Q57 114 50 113Q43 112 40 107Z','tongue')
 return defs,parts

def whale():
 body='M11 120C11 84 32 57 69 57C101 57 119 79 127 106C133 126 145 126 147 107L147 98C131 93 127 82 129 73Q129 67 138 73C149 75 152 76 157 82C163 75 179 73 182 73Q186 78 180 89C176 96 170 100 164 101C163 127 164 140 151 154C139 169 113 175 81 174C41 175 14 159 11 126Z'
 belly='M12 121C32 127 46 129 60 128C77 154 88 162 112 167C134 168 148 163 155 154C145 176 124 177 81 176C40 175 16 159 12 132Z'
 defs=face_defs()+'<radialGradient id="blue" gradientUnits="userSpaceOnUse" cx="51" cy="78" r="110"><stop stop-color="#3ac4ff"/><stop offset=".5" stop-color="#0392f0"/><stop offset="1" stop-color="#0046a3"/></radialGradient>'+radial('fin','#30bafa','#008bd9','#004d90',r='.73')+radial('belly','#e0faff','#b8e4f1','#6fa8bf',cx='.25',cy='.2',r='.73')+radial('water','#d7ffff','#52cef3','#138ac5',r='.66')+edge_filter('blue-edge','#004684','.9','5.0')+edge_filter('water-edge','#1683a5','.6','2.3')+f'<clipPath id="body-clip"><path d="{body}"/></clipPath><clipPath id="belly-clip"><path d="{belly}"/></clipPath>'
 parts=path('M85 64C84 45 78 44 69 44C53 45 55 26 68 25C83 22 89 40 88 57C92 42 103 24 117 27C136 31 130 50 115 47C101 44 94 53 91 66Z','water','water-edge')+path('M89 32C83 25 83 16 88 16C100 11 101 25 89 34Z','water','water-edge')
 defs+='<radialGradient id="tail-light" cx=".35" cy=".25" r=".72"><stop stop-color="#0ca5ed" stop-opacity=".9"/><stop offset="1" stop-color="#007acd" stop-opacity="0"/></radialGradient>'
 parts+=path(body,'blue','blue-edge')+'<g clip-path="url(#body-clip)"><ellipse cx="151" cy="84" rx="31" ry="26" fill="url(#tail-light)"/></g><g clip-path="url(#body-clip)">'+path(belly,'belly')+'<g clip-path="url(#belly-clip)">'
 for x in [16,28,40,52,64]:parts+=f'<path d="M{x} 122C{x+1} 143 {x+11} 165 {x+29} 176" fill="none" stroke="#7cb5cb" stroke-width="1.2" opacity=".58"/>'
 parts+='</g></g>'+eyes([(77,114)],7.5,10.7)
 parts+=path('M87 139C98 135 111 146 116 157C123 168 133 175 124 177C107 180 91 167 85 153Q82 141 87 139Z','fin','blue-edge')
 return defs,parts

def rebuild(slug,title):
 defs,parts={'octopus':octopus,'turtle':turtle,'whale':whale}[slug]()
 svg='<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192" role="img" aria-label="'+html.escape(title,quote=True)+'"><defs>'+defs+'</defs>'+parts+'</svg>\n'
 source=ROOT/'png'/f'{slug}.png'
 return svg,{'source':f'png/{slug}.png','sourceSha256':hashlib.sha256(source.read_bytes()).hexdigest(),'strategy':f'component-authored-reference-fitted-{slug}-with-curved-anatomy-and-material-volume'}
