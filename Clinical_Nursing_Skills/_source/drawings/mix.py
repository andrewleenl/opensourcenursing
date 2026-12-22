F='font-family="Atkinson Hyperlegible Next, Atkinson Hyperlegible, Arial, sans-serif"'
def vial(cx,top,cloudy,inverted=False,label=''):
    fill='#e9e4d6' if cloudy else '#dff0fb'
    liq='#f3efe4' if cloudy else '#cfe8f7'
    g=[]
    # upright vial: cap at top
    g.append(f'<rect x="{cx-14}" y="{top}" width="28" height="12" rx="2" fill="#8a9aa8"/>')
    g.append(f'<rect x="{cx-10}" y="{top+12}" width="20" height="10" fill="#b9c4ce"/>')
    g.append(f'<rect x="{cx-34}" y="{top+22}" width="68" height="110" rx="10" fill="#ffffff" stroke="#1E3A5F" stroke-width="2"/>')
    if inverted:
        g.append(f'<rect x="{cx-32}" y="{top+24}" width="64" height="62" rx="9" fill="{liq}"/>')
    else:
        g.append(f'<rect x="{cx-32}" y="{top+70}" width="64" height="60" rx="9" fill="{liq}"/>')
    if cloudy:
        import random; random.seed(int(cx))
        ys=(top+28,top+82) if inverted else (top+74,top+126)
        for _ in range(26):
            g.append(f'<circle cx="{cx-28+random.random()*56:.1f}" cy="{ys[0]+random.random()*(ys[1]-ys[0]):.1f}" r="1.6" fill="#b8ad93"/>')
    g.append(f'<rect x="{cx-33}" y="{top+100 if not inverted else top+94}" width="66" height="24" rx="3" fill="{"#7a5c2e" if cloudy else "#1E3A5F"}"/>')
    g.append(f'<text x="{cx}" y="{(top+118) if not inverted else (top+112)}" text-anchor="middle" {F} font-size="16" fill="#fff" font-weight="700">{label}</text>')
    s='\n'.join(g)
    if inverted:
        # flip vertically around vial centre
        c=top+70
        s=f'<g transform="translate(0,{2*c}) scale(1,-1)">'+'\n'.join(g[:-1])+'</g>'+f'<text x="{cx}" y="{top+40}" text-anchor="middle" {F} font-size="16" fill="#fff" font-weight="700">{label}</text>'
    return s
def syr(x,y,up=True,fillu=0):
    # vertical syringe, needle tip at (x,y); up=True means syringe body below the tip (needle points up)
    d=1 if up else -1
    g=[f'<line x1="{x}" y1="{y}" x2="{x}" y2="{y+d*40}" stroke="#5b6670" stroke-width="2.4"/>',
       f'<rect x="{x-6}" y="{min(y+d*40,y+d*52)}" width="12" height="12" fill="#7fb3a6" stroke="#2f5d52"/>']
    by=y+d*52; bh=110
    top=by if up else by-bh
    g.append(f'<rect x="{x-12}" y="{top}" width="24" height="{bh}" rx="3" fill="#eef3f8" stroke="#1E3A5F" stroke-width="1.8"/>')
    for k in range(1,10):
        yy=top+k*11 if up else top+bh-k*11
        g.append(f'<line x1="{x+4}" y1="{yy}" x2="{x+12}" y2="{yy}" stroke="#1E3A5F" stroke-width="1"/>')
    if fillu:
        h=fillu
        g.append(f'<rect x="{x-10}" y="{top+2 if up else top+bh-2-h}" width="20" height="{h}" fill="#cfe8f7"/>')
    pe=top+bh if up else top
    g.append(f'<line x1="{x}" y1="{pe}" x2="{x}" y2="{pe+d*30}" stroke="#1E3A5F" stroke-width="4"/>')
    g.append(f'<rect x="{x-12}" y="{pe+d*30-(0 if up else 5)}" width="24" height="5" fill="#1E3A5F"/>')
    return '\n'.join(g)
W,H=1000,600
o=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="t d">',
'<title id="t">Mixing clear and cloudy insulin in one syringe</title>',
'<desc id="d">Four steps for an order of 6 units of regular insulin and 14 units of NPH insulin. Step 1: inject 14 units of air into the cloudy NPH vial without touching the insulin, and remove the needle. Step 2: inject 6 units of air into the clear regular vial. Step 3: with the clear vial upside down, withdraw 6 units of clear insulin. Step 4: insert the needle into the cloudy vial, upside down, and withdraw 14 units, to a total of 20 units. Clear is drawn before cloudy.</desc>',
f'<rect width="{W}" height="{H}" fill="#fff"/>']
cols=[125,375,625,875]
heads=[('1','Air into CLOUDY','14 units of air;|needle above the insulin'),('2','Air into CLEAR','6 units of air'),('3','Draw up CLEAR first','withdraw 6 units'),('4','Then draw up CLOUDY','withdraw 14 units:|total 20 units')]
for i,(n,t,sub) in enumerate(heads):
    cx=cols[i]
    o.append(f'<circle cx="{cx}" cy="28" r="17" fill="#B3261E"/><text x="{cx}" y="34" text-anchor="middle" {F} font-size="18" font-weight="700" fill="#fff">{n}</text>')
    o.append(f'<text x="{cx}" y="70" text-anchor="middle" {F} font-size="17" font-weight="700" fill="#1E3A5F">{t}</text>')
    parts=sub.split('|'); o.append(f'<text x="{cx}" y="92" text-anchor="middle" {F} font-size="16" fill="#333">'+''.join(f'<tspan x="{cx}" dy="{0 if k==0 else 18}">{t}</tspan>' for k,t in enumerate(parts))+'</text>')
# step 1: upright cloudy vial, syringe from above pointing down
o.append(vial(cols[0],300,True,False,'NPH'))
o.append(syr(cols[0],350,up=False))
# step 2: upright clear vial
o.append(vial(cols[1],300,False,False,'Regular'))
o.append(syr(cols[1],350,up=False))
# step 3: inverted clear vial, syringe below pointing up, partly filled
o.append(vial(cols[2],130,False,True,'Regular'))
o.append(syr(cols[2],230,up=True,fillu=26))
# step 4: inverted cloudy vial
o.append(vial(cols[3],130,True,True,'NPH'))
o.append(syr(cols[3],230,up=True,fillu=88))
o.append(f'<rect x="20" y="530" width="{W-40}" height="50" rx="8" fill="#f3f6fa" stroke="#1E3A5F"/>')
o.append(f'<text x="{W/2}" y="561" text-anchor="middle" {F} font-size="17" fill="#1E3A5F"><tspan font-weight="700">Clear before cloudy</tspan>, so no NPH enters the regular vial. Never mix glargine, detemir or degludec with any other insulin.</text>')
o.append('</svg>')
open('cns13_mixing_insulins.svg','w').write('\n'.join(o))
