"""Rocket metal and the ForgeSworn forge mark with native heat/light fields."""
from pathlib import Path
import hashlib,html
from compact_layered_food_vectors import radial,linear,path
from compact_food_vectors import edge_filter
ROOT=Path(__file__).resolve().parent.parent

def rocket():
 hull='M54 109C69 70 94 39 123 25C143 16 163 9 173 11C186 18 170 62 164 78C148 111 125 135 95 147Z'
 nose='M119 24C140 14 165 8 172 11C180 17 175 45 169 64C148 58 131 40 119 24Z'
 flame='M61 122C46 119 34 124 28 138L38 133C27 147 23 169 21 182Q19 184 26 182C44 179 60 171 66 168L61 174C81 165 89 148 75 133Z'
 front='M63 131C75 116 83 106 90 102C103 94 96 112 84 125L62 142Q51 149 63 131Z'
 defs=edge_filter('flame-edge','#ff4b00','.9','2.3')+radial('red','#ff7067','#ed1319','#990208',r='.7')+edge_filter('red-edge','#8b0605','.62','2')+edge_filter('hull-edge','#66656c','.55','2.2')+radial('flame','#ffffb6','#ffe02d','#ff6408',cx='.65',cy='.32',r='.67')+radial('blue','#54cfff','#087dea','#003783',cx='.35',cy='.26',r='.7')+edge_filter('blue-edge','#002868','.6','1.2')+radial('ring','#e3e6ec','#999ca5','#555962',r='.75')
 defs+='<linearGradient id="hull" gradientUnits="userSpaceOnUse" x1="78" y1="63" x2="146" y2="119"><stop stop-color="#fbfcfd"/><stop offset=".3" stop-color="#edeef1"/><stop offset=".65" stop-color="#b6b7bf"/><stop offset="1" stop-color="#6a6d73"/></linearGradient>'+linear('nozzle',[('0','#a7adb2'),('.35','#7f858b'),('.7','#43484c'),('1','#74777b')],'0','0','1','1')
 defs+=f'<clipPath id="nose-clip"><path d="{nose}"/></clipPath><clipPath id="flame-clip"><path d="{flame}"/></clipPath>'
 defs+='<radialGradient id="shine"><stop stop-color="#f3ffff" stop-opacity=".8"/><stop offset="1" stop-color="#9be6ff" stop-opacity="0"/></radialGradient><radialGradient id="red-shine"><stop stop-color="#ffd9ce" stop-opacity=".8"/><stop offset="1" stop-color="#ff8c7a" stop-opacity="0"/></radialGradient>'
 defs+='<radialGradient id="flame-core"><stop stop-color="#ffffe0" stop-opacity=".95"/><stop offset=".5" stop-color="#ffffa0" stop-opacity=".5"/><stop offset="1" stop-color="#ffe93f" stop-opacity="0"/></radialGradient>'
 parts=path(flame,'flame','flame-edge')+'<g clip-path="url(#flame-clip)"><ellipse cx="51" cy="149" rx="14" ry="27" transform="rotate(36 51 149)" fill="url(#flame-core)"/></g>'
 parts+=path('M77 66C50 61 29 81 18 104C10 121 22 113 30 111L54 108Z','red','red-edge')+path('M98 126C104 140 103 162 99 172Q98 178 105 173C133 155 142 131 136 111Z','red','red-edge')
 parts+=path('M54 109L98 144L88 149Q84 151 79 147L50 124Q47 121 49 118Z','nozzle','hull-edge')+path(hull,'hull','hull-edge')+path(nose,'red','red-edge')
 parts+='<g clip-path="url(#nose-clip)"><ellipse cx="141" cy="24" rx="23" ry="5" transform="rotate(-25 141 24)" fill="url(#red-shine)"/></g><circle cx="120" cy="74" r="21" fill="url(#ring)"/><circle cx="120" cy="74" r="18" fill="url(#blue)" filter="url(#blue-edge)"/><ellipse cx="114" cy="65" rx="7" ry="5" fill="url(#shine)"/>'
 parts+=path(front,'red','red-edge')+'<ellipse cx="80" cy="118" rx="3.5" ry="15" transform="rotate(41 80 118)" fill="url(#red-shine)" opacity=".7"/>'
 return defs,parts

def forge():
 anvil='M14 95L177 95C149 120 106 153 59 173C80 156 87 136 71 120C58 111 34 103 14 95Z'
 pillar='M97 18H131V61L134 63V87L130 91H97L93 87V63L97 61Z'
 defs=linear('spark',[('0','#d26e05'),('.45','#fbb027'),('1','#fff2b4')])+linear('hammer',[('0','#222'),('.42','#040000'),('1','#120401')])+linear('heat',[('0','#fff080'),('.45','#ffb221'),('1','#b64c03')])+f'<clipPath id="anvil"><path d="{anvil}"/></clipPath><clipPath id="pillar"><path d="{pillar}"/></clipPath>'
 defs+='<linearGradient id="hammer-alpha" x2="0" y2="1"><stop stop-color="#fff" stop-opacity="0"/><stop offset=".4" stop-color="#fff" stop-opacity=".7"/><stop offset=".62" stop-color="#fff"/></linearGradient><mask id="hammer-fade"><path d="'+pillar+'" fill="url(#hammer-alpha)"/></mask><radialGradient id="heat-glow"><stop stop-color="#ff9700" stop-opacity=".95"/><stop offset=".55" stop-color="#e66c00" stop-opacity=".8"/><stop offset="1" stop-color="#ffb400" stop-opacity="0"/></radialGradient><radialGradient id="hot-face"><stop stop-color="#ffe58d"/><stop offset=".15" stop-color="#df6d19"/><stop offset=".35" stop-color="#7c230d"/><stop offset=".6" stop-color="#250601"/><stop offset="1" stop-color="#000"/></radialGradient><linearGradient id="plate-heat" gradientUnits="userSpaceOnUse" x1="0" y1="95" x2="0" y2="108"><stop stop-color="#c35517"/><stop offset=".23" stop-color="#802b0d"/><stop offset=".38" stop-color="#531708"/><stop offset=".69" stop-color="#1c0602"/><stop offset="1" stop-color="#000"/></linearGradient><filter id="heat-soft" x="8" y="8" width="176" height="176" filterUnits="userSpaceOnUse" color-interpolation-filters="sRGB"><feGaussianBlur stdDeviation="2.4"/></filter>'
 parts='<g clip-path="url(#pillar)"><path d="'+pillar+'" fill="url(#hammer)" mask="url(#hammer-fade)" filter="url(#heat-soft)"/><path d="M97 58L94 63V86L98 90H130L133 86V63L130 60" fill="none" stroke="#f99a02" stroke-width="3" filter="url(#heat-soft)"/></g>'
 defs+='<linearGradient id="pillar-heat" gradientUnits="userSpaceOnUse" x1="0" y1="25" x2="0" y2="90"><stop stop-color="#ffab09" stop-opacity="0"/><stop offset=".5" stop-color="#ffad08" stop-opacity=".35"/><stop offset="1" stop-color="#ffe379" stop-opacity=".9"/></linearGradient>'
 parts+='<path d="M97 25V61L94 63V87L98 90H130L133 86V63L131 61V25" fill="none" stroke="url(#pillar-heat)" stroke-width="2.6" filter="url(#heat-soft)"/><path d="M94 63V87L98 90H130L133 86V63" fill="none" stroke="#ffc344" stroke-width=".75" opacity=".85"/>'
 parts+='<path d="'+anvil+'" fill="#000"/><g clip-path="url(#anvil)"><ellipse cx="79" cy="139" rx="20" ry="32" fill="url(#hot-face)"/><rect x="8" y="95" width="176" height="18" fill="url(#plate-heat)"/></g><path d="M14 95H177" fill="none" stroke="url(#heat)" stroke-width="1.2"/><ellipse cx="95" cy="94" rx="14" ry="3.2" fill="url(#heat-glow)"/>'
 sparks=['M90 93L26 42L59 64Z','M88 93L39 65L69 75Z','M90 91L49 24L65 42Z','M90 91L67 47L83 69Z','M87 91L59 69L76 77Z','M89 93L54 83L77 88Z','M89 94L62 90L83 92Z','M94 91L86 62L93 78Z','M122 95L164 70L150 81Z','M128 95L166 82L150 90Z','M98 94L92 81L100 89Z','M47 50L55 56L51 53Z']
 for d in sparks:parts+=path(d,'spark',extra=' opacity=".75"')
 return defs,parts

def rebuild(slug,title):
 defs,parts={'rocket':rocket,'fs-forgesworn':forge}[slug]()
 svg='<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192" role="img" aria-label="'+html.escape(title,quote=True)+'"><defs>'+defs+'</defs>'+parts+'</svg>\n'
 source=ROOT/'png'/f'{slug}.png'
 return svg,{'source':f'png/{slug}.png','sourceSha256':hashlib.sha256(source.read_bytes()).hexdigest(),'strategy':f'component-authored-reference-fitted-{slug}-with-native-material-and-light-fields'}
