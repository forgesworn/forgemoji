"""Reference-fitted orange donkey: curved anatomy, sculpted mane and warm volume."""
from pathlib import Path
import hashlib,html
from compact_layered_food_vectors import radial,linear,path
from compact_food_vectors import edge_filter
ROOT=Path(__file__).resolve().parent.parent

def rebuild(title):
 defs=radial('fur','#ffd037','#ffa000','#cc5700',cx='.33',cy='.2',r='.64')+radial('face','#ffc533','#ffa100','#d65c00',cx='.39',cy='.28',r='.67')+radial('leg','#ffb821','#ff9700','#d66100',cx='.3',cy='.3',r='.72')+radial('ear','#ffc63d','#ff9900','#ca4f00',cx='.48',cy='.17',r='.88')+radial('inner','#ffe0a0','#ffb56d','#cc6435',cx='.32',cy='.27',r='.85')+radial('hair','#646467','#353538','#151519',cx='.3',cy='.22',r='.8')+radial('hoof','#65666b','#36363c','#17171c',cx='.29',cy='.15',r='.84')+radial('muzzle','#ffe8ae','#ffd08b','#db9956',cx='.43',cy='.2',r='.87')+radial('white','#fffef8','#fcf7e5','#c7b79c',r='.9')+radial('eye','#72522b','#251a0d','#050505',cx='.32',cy='.3',r='.67')+radial('nostril','#71350e','#512308','#341505',r='.8')+edge_filter('fur-edge','#b74400','.38','1.2')+edge_filter('hair-edge','#090a0c','.48','.75')+edge_filter('hoof-edge','#0c0d12','.45','.8')
 defs+='<radialGradient id="warm-light"><stop stop-color="#ffdf62" stop-opacity=".65"/><stop offset="1" stop-color="#ffbe22" stop-opacity="0"/></radialGradient><radialGradient id="contact"><stop stop-color="#a13d00" stop-opacity=".58"/><stop offset="1" stop-color="#bd4c00" stop-opacity="0"/></radialGradient><linearGradient id="hair-shine" x2=".7" y2="1"><stop stop-color="#9b9b9e" stop-opacity=".45"/><stop offset=".55" stop-color="#757578" stop-opacity=".15"/><stop offset="1" stop-color="#353539" stop-opacity="0"/></linearGradient>'
 p=''
 # Far legs, independently lit; curved knees and actual four hoof gaps.
 p+=path('M71 133C80 134 88 135 90 143C88 151 86 153 87 160L92 168L76 171C74 160 69 151 70 141Z','leg')
 p+=path('M117 131C126 131 129 140 130 147C132 154 135 160 140 165L125 171C121 164 120 157 116 151C112 145 111 138 117 131Z','leg')
 for d in ['M75 165Q84 165 91 162C94 166 95 171 94 174C90 178 77 178 75 173Z','M123 167Q132 169 140 164C143 168 147 175 145 177C140 181 127 180 124 177Z']:p+=path(d,'hoof','hoof-edge')
 # Curled tail and the tapered, folded black brush.
 p+='<path d="M59 114C47 129 40 123 44 113" fill="none" stroke="#dc6800" stroke-width="6" stroke-linecap="round"/><path d="M57 114C47 127 40 121 44 113" fill="none" stroke="#ff9a0a" stroke-width="4" stroke-linecap="round"/>'
 tail='M43 115C33 113 32 104 35 99C35 105 36 103 36 101C36 92 49 94 47 85C53 87 56 92 55 96C59 91 62 105 55 111C51 115 47 116 43 115Z'
 p+=path(tail,'hair','hair-edge')+path('M38 109C38 98 53 97 50 89C56 96 45 103 44 113Z','hair-shine')
 body='M53 111C64 103 76 104 84 106C98 110 108 104 114 101C126 104 129 119 130 128C133 141 126 149 114 150C98 153 80 151 70 146C57 143 48 137 51 123C49 119 49 115 53 111Z'
 p+=path(body,'fur','fur-edge')+'<ellipse cx="69" cy="113" rx="18" ry="10" fill="url(#warm-light)"/>'
 # Neck joins the chest rather than forming a sharp separate plate.
 neck='M98 83C105 82 119 83 123 92C122 105 126 109 130 121C133 133 129 142 121 146C112 151 97 145 94 135C91 124 94 109 98 98Z'
 p+=path(neck,'fur','fur-edge')+'<ellipse cx="120" cy="110" rx="16" ry="17" fill="url(#contact)"/>'
 # Near rear and fore legs have smooth broad shoulders and soft contact folds.
 p+=path('M59 122C67 117 74 125 73 137C71 146 64 149 61 155C59 159 59 164 63 169L45 173C47 164 45 155 50 149C55 142 52 132 59 122Z','leg')
 p+=path('M103 123C112 119 116 127 116 137C115 146 111 150 113 157C115 162 117 167 119 173L98 177C100 163 96 155 94 145C92 135 95 126 103 123Z','leg')
 for d in ['M45 167C51 169 57 169 63 167C66 173 68 177 65 180C59 183 46 181 44 179C42 176 43 171 45 167Z','M98 173C105 173 111 171 118 170C122 176 123 180 120 182C115 185 102 184 98 182C96 180 97 176 98 173Z']:p+=path(d,'hoof','hoof-edge')
 # Back-of-neck mane: overlapping curved locks, no straight hanging strip.
 for d in ['M101 58C96 59 91 65 90 70C96 69 100 66 102 61Z','M99 67C92 68 88 78 88 85C94 83 98 78 100 72Z','M97 80C91 81 88 89 88 99C94 96 98 91 98 86Z','M97 94C91 97 88 101 90 108C96 106 99 100 98 96Z']:p+=path(d,'hair','hair-edge')
 # Tall ears fitted separately to preserve their asymmetric tips and light.
 left='M104 62C86 58 77 45 79 25C79 16 80 9 84 8C91 8 103 23 107 38C110 48 112 57 108 62Z'
 right='M131 49C132 33 141 13 149 9C156 7 158 20 157 34C157 46 151 56 144 61Z'
 p+=path(right,'ear','fur-edge')+path('M139 53C144 36 148 18 152 15C155 22 155 37 150 46C147 51 143 55 140 57Z','inner','fur-edge')
 p+=path(left,'ear','fur-edge')+path('M104 58C89 52 82 40 83 24C83 19 84 16 85 16C94 25 101 44 104 58Z','inner','fur-edge')
 head='M112 52C122 48 135 52 142 60C151 69 150 79 153 87C157 98 151 105 139 108C125 111 110 108 104 104C96 100 97 86 98 76C99 65 104 56 112 52Z'
 p+=path(head,'face','fur-edge')+'<ellipse cx="111" cy="95" rx="11" ry="9" fill="url(#warm-light)" opacity=".42"/>'
 # Individually curved forelock strands and restrained highlight ridges.
 locks=['M110 51C110 44 115 37 122 35C123 39 116 44 115 51Z','M114 50C117 42 125 37 133 39C133 42 123 47 119 52Z','M119 51C129 46 136 42 139 49C140 52 138 57 137 59C132 54 126 52 119 51Z','M120 50C128 48 134 52 135 60L132 63C129 58 128 55 120 52Z','M119 50C126 50 132 55 131 63C130 61 124 55 119 53Z']
 for d in locks:p+=path(d,'hair','hair-edge')
 p+='<g fill="none" stroke="url(#hair-shine)" stroke-width=".8" stroke-linecap="round"><path d="M113 47Q115 40 120 38M120 45Q126 41 130 41M124 50Q134 49 137 55M123 52Q129 55 130 59M39 106Q43 99 49 96"/></g>'
 # Brows and bright eyes: tiny far eye remains distinct at reaction size.
 p+='<g fill="none" stroke="#342016" stroke-linecap="round"><path d="M109 72Q112 66 117 66" stroke-width="2.2"/><path d="M141 64Q144 61 147 65" stroke-width="1.8"/></g>'
 for x,y,rx,ry in [(116,83,7.3,9.2),(144,79,4.6,7.7)]:
  p+=f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#7d3f04"/><ellipse cx="{x+.4}" cy="{y+.6}" rx="{rx-.5}" ry="{ry-.6}" fill="url(#white)"/><ellipse cx="{x-1}" cy="{y+.8}" rx="{rx-2}" ry="{ry-1.5}" fill="url(#eye)"/><ellipse cx="{x-2.4}" cy="{y-3.1}" rx="{rx*.28}" ry="{ry*.22}" fill="#fff"/><circle cx="{x+.3}" cy="{y+4}" r=".7" fill="#bd8d41" opacity=".65"/>'
 muzzle='M127 88C135 84 143 86 150 89C160 92 158 103 152 109C145 116 133 117 125 111C119 107 120 94 127 88Z'
 p+=path(muzzle,'muzzle','fur-edge')
 p+=path('M132 96C130 95 130 98 132 100C134 102 136 101 136 99C136 97 134 95 132 96Z','nostril')+path('M152 93C150 92 150 96 150 98C151 100 153 98 154 96C154 94 154 92 152 93Z','nostril')
 p+='<path d="M126 102C128 108 134 111 140 110" fill="none" stroke="#985324" stroke-width="1.1" stroke-linecap="round"/><path d="M125.5 101.5l1.2 1" stroke="#ad682d" stroke-width="1.7" stroke-linecap="round"/>'
 svg='<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192" role="img" aria-label="'+html.escape(title,quote=True)+'"><defs>'+defs+'</defs>'+p+'</svg>\n'
 source=ROOT/'png/crypto-donkey.png'
 return svg,{'source':'png/crypto-donkey.png','sourceSha256':hashlib.sha256(source.read_bytes()).hexdigest(),'strategy':'component-authored-reference-fitted-donkey-with-curved-anatomy-sculpted-mane-warm-material-volume-and-cheerful-expression'}
