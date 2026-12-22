import importlib.util,sys
spec=importlib.util.spec_from_file_location('ang','angles.py')
src=open('angles.py').read().split('W,H=')[0]
exec(src)  # gives F, syringe, layers
W,H=960,560
o=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="t d">',
'<title id="t">The Z-track technique for intramuscular injection</title>',
'<desc id="d">Three cross-sections. Step 1: the nurse pulls the skin and fat about 2.5 to 3.5 centimetres to one side and holds it, then inserts the needle at 90 degrees into the muscle. Step 2: the nurse injects the medication and withdraws the needle while still holding the skin. Step 3: the nurse releases the skin; the skin and fat slide back, so the needle track is broken into a zigzag and the medication stays sealed in the muscle.</desc>',
f'<rect width="{W}" height="{H}" fill="#fff"/>',
'<defs><marker id="ar" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#B3261E"/></marker></defs>']
heads=[('1','Pull and hold','Pull skin and fat 2.5–3.5 cm|aside; insert at 90°'),('2','Inject, then withdraw','Keep holding the skin|as the needle comes out'),('3','Release','The track breaks into|a zigzag and seals')]
pw=270;gap=30;x0=45;top=318
for i,(n,t,sub) in enumerate(heads):
    px=x0+i*(pw+gap); cx=px+pw/2
    o.append(f'<circle cx="{cx}" cy="28" r="17" fill="#B3261E"/><text x="{cx}" y="34" text-anchor="middle" {F} font-size="18" font-weight="700" fill="#fff">{n}</text>')
    o.append(f'<text x="{cx}" y="70" text-anchor="middle" {F} font-size="18" font-weight="700" fill="#1E3A5F">{t}</text>')
    parts=sub.split('|'); o.append(f'<text x="{cx}" y="92" text-anchor="middle" {F} font-size="16" fill="#333">'+''.join(f'<tspan x="{cx}" dy="{0 if k==0 else 18}">{t}</tspan>' for k,t in enumerate(parts))+'</text>')
    L,(s,d,f,m)=layers(px,pw,top)
    o.append(L)
    shift=-34
    if i in (0,1):
        # dashed line marks where the skin started; arrow shows pull
        o.append(f'<line x1="{cx}" y1="{s-30}" x2="{cx}" y2="{f}" stroke="#1E3A5F" stroke-dasharray="5 4" stroke-width="1.5"/>')
        o.append(f'<line x1="{cx+10}" y1="{s-14}" x2="{cx+shift-30}" y2="{s-14}" stroke="#B3261E" stroke-width="3" marker-end="url(#ar)"/>')
        o.append(f'<text x="{cx+shift-36}" y="{s-22}" text-anchor="end" {F} font-size="17" fill="#B3261E">hold</text>')
        # medication
    if i==0:
        o.append(syringe(cx+shift,f+40,90,needle=118))
    if i==1:
        o.append(f'<ellipse cx="{cx+shift}" cy="{f+46}" rx="20" ry="12" fill="#7b4fa0" opacity=".85"/>')
        o.append(f'<line x1="{cx+shift}" y1="{s}" x2="{cx+shift}" y2="{f+38}" stroke="#8a2f2a" stroke-width="2" stroke-dasharray="3 3"/>')
        o.append(syringe(cx+shift,s-22,90,needle=36))
    if i==2:
        o.append(f'<ellipse cx="{cx+shift}" cy="{f+46}" rx="20" ry="12" fill="#7b4fa0" opacity=".85"/>')
        o.append(f'<polyline points="{cx},{s} {cx},{f} {cx+shift},{f} {cx+shift},{f+38}" fill="none" stroke="#1E3A5F" stroke-width="2.5" stroke-dasharray="4 3"/>')
        o.append(f'<text x="{cx+10}" y="{d+30}" {F} font-size="16" fill="#1E3A5F"><tspan x="{cx+10}">track in</tspan><tspan x="{cx+10}" dy="18">skin and fat</tspan></text>')
        o.append(f'<text x="{cx+shift+28}" y="{f+52}" {F} font-size="16" fill="#fff">medication</text>')
o.append(f'<text x="{W/2}" y="{H-10}" text-anchor="middle" {F} font-size="16" fill="#444">Layers are not to scale. The purple area is the medication in the muscle.</text>')
o.append('</svg>')
open('cns13_z_track.svg','w').write('\n'.join(o))
