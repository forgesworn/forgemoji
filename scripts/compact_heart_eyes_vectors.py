"""Heart eyes with deliberate paired lobes, deep clefts and tapered points."""
from pathlib import Path
import hashlib,html,xml.etree.ElementTree as ET
from compact_layered_food_vectors import radial,path
from compact_food_vectors import edge_filter
ROOT=Path(__file__).resolve().parent.parent

def rebuild(title):
    # Retain the approved shared face material, without changing its master.
    ET.register_namespace('', 'http://www.w3.org/2000/svg')
    happy=ET.parse(ROOT/'sources/vectors/happy.svg').getroot()
    ids={'face','gold','edge-color','edge-mask','sphere-shading','top-shine','cheek','right-cheek'}
    defs=''.join(ET.tostring(n,encoding='unicode') for n in happy.find('{http://www.w3.org/2000/svg}defs') if n.get('id') in ids)
    defs+=radial('heart-red','#ff6575','#f51b36','#a80020',cx='.32',cy='.20',r='.82')+edge_filter('heart-rim','#96011c','.5','1.3')
    defs+=radial('mouth','#794004','#4b1d00','#261000',cx='.5',cy='.9',r='.9')
    defs+='<radialGradient id="heart-gloss"><stop stop-color="#ffdae0" stop-opacity=".87"/><stop offset="1" stop-color="#ff8b9e" stop-opacity="0"/></radialGradient>'
    p='<use href="#face" fill="url(#gold)"/><use href="#face" fill="url(#edge-color)" mask="url(#sphere-shading)"/><use href="#face" fill="url(#top-shine)"/><use href="#face" fill="url(#cheek)"/><use href="#face" fill="url(#right-cheek)"/>'
    # Smooth lobe arcs meet at a deliberate cleft; both flanks taper into one point.
    heart='M0-10C-6-25-23-25-27-12C-33 5-14 17 0 29C14 17 33 5 27-12C23-25 6-25 0-10Z'
    for x,y,a in [(56,80,-18),(135,80,18)]:
        p+=f'<g transform="translate({x} {y}) rotate({a})">'+path(heart,'heart-red')
        # A small upper-lobe sheen leaves the notch and point unobscured.
        p+='<ellipse cx="-14" cy="-12" rx="8" ry="5.5" fill="url(#heart-gloss)"/></g>'
    p+=path('M55 123C79 131 110 133 132 124Q139 120 136 129C130 148 115 157 96 157C77 157 61 148 54 129Q51 121 55 123Z','mouth')
    p+='<path d="M61 146Q95 166 128 144" fill="none" stroke="#ffda53" stroke-width="1.2" opacity=".75" stroke-linecap="round"/>'
    svg='<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192" role="img" aria-label="'+html.escape(title,quote=True)+'"><defs>'+defs+'</defs>'+p+'</svg>\n'
    source=ROOT/'png/heart-eyes.png'
    return svg,{'source':'png/heart-eyes.png','sourceSha256':hashlib.sha256(source.read_bytes()).hexdigest(),'strategy':'component-authored-heart-eyes-with-distinct-lobes-clefts-and-points-and-approved-shared-face-shading'}
