# Figure: needle angles for ID, SC and IM injections (original figure for the book)
F='font-family="Atkinson Hyperlegible Next, Atkinson Hyperlegible, Arial, sans-serif"'
def syringe(x,y,ang,needle=70):
    # tip at origin, syringe extends left (-x); needle points right; rotate by ang (deg, clockwise)
    n=needle
    return f'''<g transform="translate({x},{y}) rotate({ang})">
<line x1="0" y1="0" x2="{-n}" y2="0" stroke="#5b6670" stroke-width="2.4"/>
<path d="M0,0 l-9,-2.2 v4.4 z" fill="#5b6670"/>
<rect x="{-n-14}" y="-5" width="14" height="10" rx="2" fill="#7fb3a6" stroke="#2f5d52" stroke-width="1.2"/>
<rect x="{-n-78}" y="-11" width="64" height="22" rx="3" fill="#eef3f8" stroke="#1E3A5F" stroke-width="1.6"/>
<rect x="{-n-70}" y="-7" width="44" height="14" fill="#9cc3e6" opacity=".8"/>
<line x1="{-n-78}" y1="0" x2="{-n-112}" y2="0" stroke="#1E3A5F" stroke-width="4"/>
<rect x="{-n-116}" y="-13" width="6" height="26" rx="2" fill="#1E3A5F"/>
</g>'''
def layers(x0,w,top):
    s=top; d=s+26; f=d+74; m=f+92
    out=f'''<rect x="{x0}" y="{s}" width="{w}" height="8" fill="#e9a58f"/>
<rect x="{x0}" y="{s+8}" width="{w}" height="18" fill="#f6c9b6"/>
<rect x="{x0}" y="{d}" width="{w}" height="74" fill="#fbe7a6"/>'''
    for i in range(6):
        for j in range(3):
            out+=f'<ellipse cx="{x0+18+i*(w-30)/5:.0f}" cy="{d+14+j*22}" rx="13" ry="9" fill="none" stroke="#e3c46a" stroke-width="1"/>'
    out+=f'<rect x="{x0}" y="{f}" width="{w}" height="92" fill="#c8675e"/>'
    for k in range(5):
        out+=f'<line x1="{x0}" y1="{f+12+k*17}" x2="{x0+w}" y2="{f+12+k*17}" stroke="#a54b44" stroke-width="1.4"/>'
    out+=f'<rect x="{x0}" y="{s}" width="{w}" height="{m-s}" fill="none" stroke="#1E3A5F" stroke-width="1.2"/>'
    return out,(s,d,f,m)
W,H=960,500
svg=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="t d">',
'<title id="t">Needle angles for intradermal, subcutaneous and intramuscular injections</title>',
'<desc id="d">Three cross-sections of skin, subcutaneous fat and muscle. Intradermal: needle at 5 to 15 degrees, bevel up, tip in the dermis, raising a wheal. Subcutaneous: needle at 90 degrees, or 45 degrees for a longer needle or a lean client, tip in the fat layer. Intramuscular: needle at 90 degrees through skin and fat into muscle.</desc>',
f'<rect width="{W}" height="{H}" fill="#ffffff"/>']
panels=[('Intradermal (ID)','5° to 15°, bevel up',),('Subcutaneous (subcut)','90°, or 45°',),('Intramuscular (IM)','90°',)]
pw=270; gap=30; x0=60; top=250
for i,(t,a) in enumerate(panels):
    px=x0+i*(pw+gap)
    L,(s,d,f,m)=layers(px,pw,top)
    svg.append(L)
    svg.append(f'<text x="{px+pw/2}" y="34" text-anchor="middle" {F} font-size="21" font-weight="700" fill="#1E3A5F">{t}</text>')
    svg.append(f'<text x="{px+pw/2}" y="60" text-anchor="middle" {F} font-size="17" fill="#B3261E" font-weight="700">{a}</text>')
    if i==0:
        svg.append(f'<path d="M{px+148},{s} q22,-16 44,0" fill="#f6c9b6" stroke="#e9a58f" stroke-width="2"/>')
        svg.append(syringe(px+175,s+11,8,needle=70))
        svg.append(f'<text x="{px+205}" y="{s-22}" {F} font-size="16" fill="#1E3A5F">wheal</text>')
    elif i==1:
        svg.append(syringe(px+55,d+44,90,needle=70))
        svg.append(syringe(px+240,d+40,45,needle=74))
        svg.append(f'<text x="{px+55}" y="{m+22}" text-anchor="middle" {F} font-size="16" fill="#1E3A5F">90°</text>')
        svg.append(f'<text x="{px+225}" y="{m+22}" text-anchor="middle" {F} font-size="16" fill="#1E3A5F">45°</text>')
    else:
        svg.append(syringe(px+pw/2,f+46,90,needle=150))
# layer labels on the right
lx=x0+3*pw+2*gap+10
for y,lab in [(top+14,'Epidermis and dermis'),(top+62,'Subcutaneous tissue'),(top+148,'Muscle')]:
    pass
svg.append(f'<text x="{x0-10}" y="{top+19}" text-anchor="end" {F} font-size="15" fill="#1E3A5F">Skin</text>')
svg.append(f'<text x="{x0-10}" y="{top+66}" text-anchor="end" {F} font-size="15" fill="#1E3A5F">Fat</text>')
svg.append(f'<text x="{x0-10}" y="{top+150}" text-anchor="end" {F} font-size="15" fill="#1E3A5F">Muscle</text>')
svg.append(f'<text x="{W/2}" y="{H-8}" text-anchor="middle" {F} font-size="15" fill="#444">Layers are not to scale. Choose a needle length that puts the tip in the right layer for this client.</text>')
svg.append('</svg>')
open('cns13_needle_angles.svg','w').write('\n'.join(svg))
