import re
P='src/images/'
def svg(name,w,h,body):
    open(P+name,'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img">{body}</svg>\n')
# Waage: tilt = Höhe der linken/rechten Schale (y)
def waage(name,yl,yr,steine_l,steine_r):
    s='<rect width="1000" height="600" fill="#f7f3ea"/><rect x="470" y="150" width="60" height="400" fill="#7a5a3a"/><rect x="380" y="540" width="240" height="30" rx="6" fill="#5a3f26"/>'
    # Balken
    s+=f'<line x1="220" y1="{yl-250}" x2="780" y2="{yr-250}" stroke="#5a3f26" stroke-width="18" stroke-linecap="round"/><circle cx="500" cy="{(yl+yr)/2-250}" r="22" fill="#c9a24a" stroke="#5a3f26" stroke-width="5"/>'
    for x,y,st in ((220,yl,steine_l),(780,yr,steine_r)):
        s+=f'<line x1="{x}" y1="{y-250}" x2="{x-110}" y2="{y-30}" stroke="#5a3f26" stroke-width="5"/><line x1="{x}" y1="{y-250}" x2="{x+110}" y2="{y-30}" stroke="#5a3f26" stroke-width="5"/>'
        s+=f'<path d="M{x-130} {y-30} H{x+130} Q{x+120} {y+40} {x} {y+45} Q{x-120} {y+40} {x-130} {y-30}Z" fill="#d9c9a3" stroke="#5a3f26" stroke-width="6"/>'
        for dx,r,dash in st:
            d=' stroke-dasharray="8 6"' if dash else ''
            s+=f'<circle cx="{x+dx}" cy="{y-30-r}" r="{r}" fill="{"#fff" if dash else "#6b7a8f"}" fill-opacity="{0 if dash else 1}" stroke="#333" stroke-width="4"{d}/>'
    svg(name,1000,600,s)
waage('waage-1.svg',470,470,[(-40,14,True),(30,18,True)],[(-30,16,True),(35,12,True)])   # Wünsche, noch nichts erreicht
waage('waage-2.svg',470,470,[(-35,18,True),(35,14,True)],[(-30,18,True),(35,14,True)])   # Entwürfe, nicht verwirklicht
waage('waage-3.svg',540,400,[(-55,34,False),(20,40,False),(75,26,False)],[(0,14,False)])  # Einheit schwer, Freiheit leicht
# Fahne
svg('fahne-schwarz-rot-gold.svg',500,300,'<rect width="500" height="100" fill="#000"/><rect y="100" width="500" height="100" fill="#d00"/><rect y="200" width="500" height="100" fill="#ffce00"/>')
# Kaiserproklamation (Nachzeichnung als Schema)
s='<rect width="1000" height="600" fill="#efe4c8"/>'
s+='<rect x="30" y="30" width="940" height="360" fill="#f7f0dc" stroke="#9a8a5a" stroke-width="6"/>'
for i in range(6): s+=f'<rect x="{80+i*150}" y="60" width="90" height="300" fill="#cfe0ea" stroke="#9a8a5a" stroke-width="5"/>'
s+='<rect x="380" y="330" width="240" height="40" fill="#a33" stroke="#533" stroke-width="4"/>'  # Podest
def mann(x,y,c,hoehe=150,arm=False):
    a=f'<line x1="{x}" y1="{y+40}" x2="{x+30}" y2="{y-10}" stroke="#222" stroke-width="8"/>' if arm else ''
    return f'<circle cx="{x}" cy="{y-hoehe+20}" r="20" fill="#e8c9a0" stroke="#222" stroke-width="3"/><rect x="{x-28}" y="{y-hoehe+40}" width="56" height="{hoehe-40}" rx="10" fill="{c}" stroke="#222" stroke-width="3"/>{a}'
s+=mann(500,350,'#1f3a6b',170)           # Wilhelm I (Mitte, auf dem Podest)
s+=mann(430,350,'#fff',150)               # Bismarck (weiße Uniform)
s+=mann(360,350,'#44413a',140)
s+=mann(300,350,'#556b2f',140)
s+=mann(570,350,'#3a3a5a',140)
s+=mann(640,350,'#5a3a3a',140,True)       # Großherzog von Baden ruft Hoch
for k in range(9): s+=f'<line x1="{120+k*95}" y1="520" x2="{120+k*95}" y2="400" stroke="#333" stroke-width="5"/><path d="M{120+k*95} 400 l45 12 l-45 14z" fill="{["#000","#d00","#ffce00"][k%3]}" stroke="#333" stroke-width="2"/>' 
s+='<rect x="30" y="540" width="940" height="40" fill="#d9ccac"/>'
svg('kaiserproklamation-nachzeichnung.svg',1000,600,s)
open(P+'.keep','w').write('')
