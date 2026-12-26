from pathlib import Path
from html import escape

ROOT = Path(__file__).resolve().parents[1]
DEFS = '''<defs>
<linearGradient id="steel" x2="0" y2="1"><stop stop-color="#53606a"/><stop offset=".12" stop-color="#262c31"/><stop offset=".52" stop-color="#11161a"/><stop offset=".9" stop-color="#303a42"/><stop offset="1" stop-color="#111416"/></linearGradient>
<linearGradient id="copper" x2="0" y2="1"><stop stop-color="#41271e"/><stop offset=".2" stop-color="#e5a56a"/><stop offset=".43" stop-color="#a65e36"/><stop offset=".66" stop-color="#643b28"/><stop offset=".85" stop-color="#c38650"/><stop offset="1" stop-color="#36231d"/></linearGradient>
<radialGradient id="glass"><stop stop-color="#1d5156"/><stop offset="1" stop-color="#0a2027"/></radialGradient>
</defs>'''
def write(path, w, h, body):
    (ROOT / 'assets' / path).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}">{DEFS}{body}</svg>', encoding='utf-8')

def pipe(d):
    return f'<path d="{d}" fill="none" stroke="#16191b" stroke-width="25" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="#945b3a" stroke-width="19" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="url(#copper)" stroke-width="19" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="#79d9d5" stroke-width="2" stroke-dasharray="17 9" opacity=".8"/>'

def coupling(x, y):
    return f'<rect x="{x-12}" y="{y-15}" width="24" height="30" rx="3" fill="url(#steel)" stroke="#b97749" stroke-width="2"/><path d="M{x-6} {y-12}v24 M{x+6} {y-12}v24" stroke="#ae7c58" stroke-width="2"/>'

for name, d in [('pipe-horizontal','M8 25 H872'),('pipe-elbow','M16 5 V25 H864 V45'),('pipe-elbow-reverse','M864 5 V25 H16 V45')]:
    write('connectors/'+name+'.svg',880,50,pipe(d)+''.join(coupling(x,25) for x in (65,220,440,660,815)))
write('connectors/pipe-vertical.svg',50,100,pipe('M25 0 V100'))
write('connectors/coupling.svg',70,44,pipe('M0 22 H70')+coupling(35,22))

icons = {
 'varavuselavu': '<rect x="68" y="27" width="104" height="55" rx="6"/><path d="M80 40h32m-32 11h54m-54 11h26M145 39v25m-8-17 8-8 8 8"/><circle cx="160" cy="70" r="17" fill="#6f4529"/><path d="M154 70h12m-6-6v12"/>',
 'pootu': '<circle cx="120" cy="54" r="33" fill="#203137"/><circle cx="120" cy="54" r="24"/><circle cx="120" cy="54" r="9" fill="#b97749"/><path d="M120 30v48M96 54h48M103 37l34 34M137 37l-34 34"/>',
 'gridsense': '<rect x="59" y="25" width="122" height="58" rx="5" fill="url(#glass)"/><path d="M64 56h16l9-18 13 32 15-22 10 8h12l10-25 13 25h14"/><circle cx="81" cy="75" r="3" fill="#fac482"/>',
 'leaveflow': '<rect x="103" y="20" width="34" height="20" rx="4"/><rect x="67" y="65" width="34" height="20" rx="4"/><rect x="139" y="65" width="34" height="20" rx="4"/><path d="M120 40v13H84v12m36-12h36v12"/><path d="M112 30h16M76 75h16m56 0h16"/>',
 'choosebetter': '<path d="M70 25h100l-31 38v20h-38V63z" fill="#28363b"/><path d="M88 38h64m-52 11h40m-27 19h14"/><path d="M62 89h116"/><circle cx="81" cy="89" r="5"/><circle cx="159" cy="89" r="5"/>',
 'esp32': '<rect x="91" y="31" width="58" height="52" rx="4" fill="#203c3d"/><path d="M102 40h36v32h-36zM76 40h15m-15 13h15m-15 13h15m58-26h15m-15 13h15m-15 13h15M111 31V20m18 11V20M111 83v12m18-12v12"/><path d="M162 24q15-17 30 0m-24 5q9-10 18 0"/>'
}
for name, art in icons.items():
    frame='<rect x="3" y="3" width="234" height="101" rx="8" fill="url(#steel)" stroke="#8c5639" stroke-width="3"/>'+pipe('M0 54 H43 M197 54 H240')
    frame+=''.join(f'<circle cx="{x}" cy="{y}" r="3" fill="#d9a474" stroke="#14191b"/>' for x in (12,228) for y in (12,94))
    write('auxiliary/'+name+'.svg',240,107,frame+f'<g fill="none" stroke="#83d7d3" stroke-width="2.4" stroke-linejoin="round">{art}</g>')

components=[
    ('LANGUAGES','Python / C / JS','<path d="M-15-2v-9q0-6 8-6h12q7 0 7 7v8H-5v8h-10z" fill="#68a9d0"/><path d="M15 2v9q0 6-8 6H-5q-7 0-7-7V2H5v-8h10z" fill="#e7c45f"/><circle cx="-6" cy="-11" r="2" fill="#15242b"/><circle cx="6" cy="11" r="2" fill="#15242b"/>'),
    ('BACKEND','Node / FastAPI','<path d="M0-19 17-9v18L0 19-17 9V-9z" fill="none" stroke="#8bc96b" stroke-width="2"/><text y="5" fill="#8bc96b" font-family="sans-serif" font-size="14" font-weight="bold" text-anchor="middle">JS</text>'),
    ('FRONTEND','React / Next','<g fill="none" stroke="#83d7e7" stroke-width="1.8"><ellipse rx="20" ry="8"/><ellipse rx="20" ry="8" transform="rotate(60)"/><ellipse rx="20" ry="8" transform="rotate(120)"/></g><circle r="3" fill="#83d7e7"/>'),
    ('DATA','Mongo / SQL','<path d="M0-21C-17-5-16 10 0 18 16 9 17-5 0-21z" fill="#74c783"/><path d="M0-16v38" stroke="#d3e5b3" stroke-width="1.5"/>'),
    ('ML + AI','Torch / RAG','<path d="M0-21 13-8a17 17 0 1 1-24 0" fill="none" stroke="#ed7956" stroke-width="5" stroke-linecap="round"/><circle cx="10" cy="-16" r="3" fill="#ed7956"/>'),
    ('DEV TOOLS','Git / Docker','<path d="M0-20 20 0 0 20-20 0z" fill="#ed8a66"/><path d="M-8-8 8 8M0 0V12" stroke="#172127" stroke-width="2.5"/><g fill="#172127"><circle cx="-8" cy="-8" r="3"/><circle cx="8" cy="8" r="3"/><circle cy="12" r="3"/></g>')
]
body='<rect x="2" y="2" width="876" height="144" rx="10" fill="url(#steel)" stroke="#a96d46" stroke-width="3"/>'+pipe('M0 73 H880')
for i,(name,sub,symbol) in enumerate(components):
    x=17+i*143
    body+=f'<rect x="{x}" y="14" width="131" height="120" rx="7" fill="#10191d" stroke="#95613f" stroke-width="2"/><circle cx="{x+65}" cy="58" r="28" fill="url(#glass)" stroke="#b77e4c" stroke-width="4"/><g transform="translate({x+65} 58)">{symbol}</g><text x="{x+65}" y="102" font-family="sans-serif" font-size="11" font-weight="bold" text-anchor="middle" fill="#edbc88">{name}</text><text x="{x+65}" y="119" font-family="sans-serif" font-size="10" text-anchor="middle" fill="#b9c7cb">{sub}</text>'
write('components/technology-panel.svg',880,148,body)
