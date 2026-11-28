"""Bounded native fur curves fitted to bright hair features, not colour regions.

Only centreline geometry is extracted. All curves share an authored warm-grey
material; eye glass and green mouthparts are excluded from this fur component.
"""
from collections import deque
from pathlib import Path
import cv2
import numpy as np
from PIL import Image


def fitted_fur(root: Path, limit=320):
    size = 768
    original = Image.open(root / 'sources/jumping-spider.png').convert('RGBA')
    alpha = np.asarray(original)[:, :, 3]
    yy, xx = np.where(alpha >= 32)
    original = original.crop((int(xx.min()), int(yy.min()), int(xx.max()) + 1, int(yy.max()) + 1))
    original.thumbnail((704, 704), Image.Resampling.LANCZOS)
    canvas = Image.new('RGBA', (size, size))
    canvas.paste(original, ((size-original.width)//2, (size-original.height)//2))
    rgba = np.asarray(canvas)
    grey = cv2.cvtColor(rgba[:, :, :3], cv2.COLOR_RGB2GRAY).astype(float)
    detail = cv2.GaussianBlur(grey, (0, 0), .65) - cv2.GaussianBlur(grey, (0, 0), 1.8)
    yy, xx = np.indices(grey.shape); x, y = xx / 4, yy / 4
    allowed = (rgba[:, :, 3] > 220) & (grey > 55)
    for cx,cy,rx,ry in [(77,76,8,9),(100,75,16.7,16),(131,71,15,15.5),(149,66,6.2,8)]:
        allowed &= ((x-cx)/rx)**2 + ((y-cy)/ry)**2 > 1
    allowed &= ~((x>100) & (x<134) & (y>94) & (y<119))
    binary = ((detail > 7) & allowed).astype('uint8') * 255
    skeleton = np.zeros_like(binary)
    element = cv2.getStructuringElement(cv2.MORPH_CROSS, (3,3))
    while cv2.countNonZero(binary):
        eroded = cv2.erode(binary, element)
        skeleton |= cv2.subtract(binary, cv2.dilate(eroded, element))
        binary = eroded
    count, labels, stats, _ = cv2.connectedComponentsWithStats(skeleton, 8)
    candidates = []
    for label in range(1,count):
        if not 8 <= stats[label, cv2.CC_STAT_AREA] <= 220: continue
        ys,xs = np.where(labels == label)
        pixels = set(zip(xs.tolist(),ys.tolist()))
        def longest(start):
            parents={start:None}; queue=deque([start]);last=start
            while queue:
                last=queue.popleft(); px,py=last
                for dx in [-1,0,1]:
                    for dy in [-1,0,1]:
                        neighbour=(px+dx,py+dy)
                        if (dx or dy) and neighbour in pixels and neighbour not in parents:
                            parents[neighbour]=last;queue.append(neighbour)
            chain=[]
            while last is not None:chain.append(last);last=parents[last]
            return chain
        chain=longest(longest(min(pixels))[0])
        if not 10 <= len(chain) <= 70: continue
        points=cv2.approxPolyDP(np.array(chain,dtype='float32')[:,None,:],1.1,False)[:,0,:]/4
        if len(points)<2:continue
        candidates.append((len(chain),points))
    paths=[]
    for _,points in sorted(candidates,key=lambda item:-item[0])[:limit]:
        start=points[0]; d=f'M{start[0]:.2f} {start[1]:.2f}'
        if len(points)==2:
            end=points[-1];d+=f'L{end[0]:.2f} {end[1]:.2f}'
        else:
            mid=(points[0]+points[1])/2;d+=f'L{mid[0]:.2f} {mid[1]:.2f}'
            for index in range(1,len(points)-1):
                control=points[index];end=(points[index]+points[index+1])/2
                d+=f'Q{control[0]:.2f} {control[1]:.2f} {end[0]:.2f} {end[1]:.2f}'
            end=points[-1];d+=f'L{end[0]:.2f} {end[1]:.2f}'
        paths.append(d)
    return '<g fill="none" stroke="#b8aa9e" stroke-width=".17" stroke-linecap="round" stroke-linejoin="round" opacity=".6" filter="url(#fur-softness)"><path d="'+''.join(paths)+'"/></g>'
