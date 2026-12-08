#!/usr/bin/env python3
"""Draw Born East's own fine-line motif: a horizon, a half sun and 5 rays at the
same angles as the logo (10, 50, 90, 130, 170 degrees). Plain SVG strokes only."""
import math
OUT='/workspace/KSquad/born-east/img/'
COL='#8A7440'

def rays(cx,cy,r0,lens,uid,sw=1.1):
    s='';defs=''
    for i,(a,L) in enumerate(zip((10,50,90,130,170),lens)):
        t=math.radians(a);dx,dy=math.cos(t),-math.sin(t)
        x1,y1=cx+dx*r0,cy+dy*r0;x2,y2=cx+dx*(r0+L),cy+dy*(r0+L)
        defs+=f'<linearGradient id="{uid}{i}" gradientUnits="userSpaceOnUse" x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}"><stop offset="0" stop-color="{COL}" stop-opacity=".85"/><stop offset="1" stop-color="{COL}" stop-opacity="0"/></linearGradient>'
        s+=f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="url(#{uid}{i})" stroke-width="{sw}" stroke-linecap="round"/>'
    return defs,s

def arcs(cx,cy,rs,sw=1.1):
    return ''.join(f'<path d="M{cx-r} {cy}A{r} {r} 0 0 1 {cx+r} {cy}" fill="none" stroke="{COL}" stroke-width="{sw}" stroke-opacity="{op}"/>' for r,op in rs)

# wide band 1440x340, horizon at y=210
W,H,HY=1440,340,210
cx=1010
defs,r=rays(cx,HY,104,(70,120,150,120,70),'h')
body=arcs(cx,HY,[(78,.9),(62,.55),(46,.35)])
# horizon line, broken around nothing: full width
body+=f'<line x1="0" y1="{HY}" x2="{W}" y2="{HY}" stroke="{COL}" stroke-width="1.1" stroke-opacity=".7"/>'
# fields below the horizon: gently waving lines, spacing grows with distance
y=HY;gap=7
for i in range(11):
    y+=gap;gap*=1.28
    amp=1.2+i*.55;ph=i*0.9
    pts=[]
    for x in range(0,W+1,20):
        yy=y+amp*math.sin(x/(150+i*26)+ph)
        pts.append(f'{x} {yy:.1f}')
    d='M'+' L'.join(pts)
    op=max(.08,.5-i*.04)
    body+=f'<path d="{d}" fill="none" stroke="{COL}" stroke-width="1" stroke-opacity="{op:.2f}"/>'
open(OUT+'motif-horizon.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMax slice" aria-hidden="true"><defs>{defs}</defs>{r}{body}</svg>')

# small mark for inner-page headings, 260x150
W2,H2,HY2=260,150,118
cx2=140
d2,r2=rays(cx2,HY2,44,(30,50,64,50,30),'s',1)
b2=arcs(cx2,HY2,[(34,.9),(26,.5),(18,.3)],1)
b2+=f'<line x1="0" y1="{HY2}" x2="{W2}" y2="{HY2}" stroke="{COL}" stroke-width="1" stroke-opacity=".7"/>'
y=HY2;gap=5
for i in range(4):
    y+=gap;gap*=1.35
    b2+=f'<line x1="{20+i*12}" y1="{y:.1f}" x2="{W2-i*14}" y2="{y:.1f}" stroke="{COL}" stroke-width=".9" stroke-opacity="{.4-i*.08:.2f}"/>'
open(OUT+'motif-sun.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W2} {H2}" aria-hidden="true"><defs>{d2}</defs>{r2}{b2}</svg>')
