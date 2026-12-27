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

# Enamel-style product stickers for the shipped applications.
PRODUCT_DEFS = """<defs>
<linearGradient id="frame" x1="0" y1="0" x2=".1" y2="1"><stop stop-color="#dcab78"/><stop offset=".16" stop-color="#805539"/><stop offset=".47" stop-color="#241f20"/><stop offset=".8" stop-color="#a9754d"/><stop offset="1" stop-color="#493328"/></linearGradient>
<radialGradient id="inset"><stop stop-color="#35444b"/><stop offset="1" stop-color="#101619"/></radialGradient>
<linearGradient id="gold" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#ffdb93"/><stop offset=".4" stop-color="#c78b46"/><stop offset="1" stop-color="#674026"/></linearGradient>
<linearGradient id="paper" x1="0" y1="0" x2=".3" y2="1"><stop stop-color="#f4e8d2"/><stop offset="1" stop-color="#b7a28b"/></linearGradient>
<linearGradient id="iron" x1="0" y1="0" x2="1" y2=".9"><stop stop-color="#9aafb4"/><stop offset=".45" stop-color="#485c62"/><stop offset="1" stop-color="#202e34"/></linearGradient>
<pattern id="grain" width="5" height="5" patternUnits="userSpaceOnUse"><path d="M0 1h5" stroke="#c2cec9" stroke-opacity=".035" stroke-width=".6"/></pattern>
</defs>"""

product_stickers = {
    "varavuselavu": (
        "#e9b66e",
        """<g transform="translate(0 -1)">
<rect x="90" y="31" width="180" height="90" rx="11" fill="#131e24" stroke="#a77d50" stroke-width="2"/>
<rect x="98" y="38" width="164" height="76" rx="6" fill="#22333a" stroke="#4b5f63"/>
<path d="M186 94v-14h12v14m7 0V67h12v27m7 0V54h12v40m7 0V44h12v50" fill="#5bc5b4" stroke="#9be6d8" stroke-width=".8"/>
<path d="M178 94h80" stroke="#748e88" stroke-width="1.4"/>
<circle cx="137" cy="58" r="15" fill="#1a2428" stroke="#a77d50" stroke-width="2"/><circle cx="169" cy="58" r="15" fill="#1a2428" stroke="#a77d50" stroke-width="2"/>
<ellipse cx="153" cy="77" rx="33" ry="27" fill="url(#paper)" stroke="#ead9bc" stroke-width="1.5"/>
<ellipse cx="140" cy="75" rx="8" ry="11" transform="rotate(25 140 75)" fill="#283238"/><ellipse cx="166" cy="75" rx="8" ry="11" transform="rotate(-25 166 75)" fill="#283238"/>
<circle cx="142" cy="72" r="2.5" fill="#e8eeee"/><circle cx="164" cy="72" r="2.5" fill="#e8eeee"/>
<path d="M149 85q4 4 8 0m-4 1v4" stroke="#263238" stroke-width="2" stroke-linecap="round"/>
<circle cx="107" cy="104" r="19" fill="url(#gold)" stroke="#f5cb84" stroke-width="2"/><circle cx="107" cy="104" r="14.5" fill="none" stroke="#835b36" stroke-width="1.2"/><text x="107" y="111" fill="#48311e" font-size="21" font-weight="bold" font-family="Arial,sans-serif" text-anchor="middle">₹</text>
</g>"""),
    "pootu": (
        "#81c9c5",
        """<g>
<path d="M115 40h130l13 13v56l-13 13H115l-13-13V53z" fill="url(#iron)" stroke="#ceaa80" stroke-width="2"/>
<rect x="113" y="50" width="134" height="61" rx="7" fill="#15232b" stroke="#657d82" stroke-width="1.5"/>
<circle cx="181" cy="80" r="30" fill="#27383e" stroke="url(#gold)" stroke-width="3"/>
<circle cx="181" cy="80" r="24" fill="#15252a" stroke="#91aba9" stroke-width="1.3"/>
<path d="M168 79h26v18h-26z" fill="url(#gold)" stroke="#e2b578" stroke-width="1.2"/>
<path d="M173 79v-7a8 8 0 0 1 16 0v7" fill="none" stroke="#e2b578" stroke-width="4"/>
<circle cx="181" cy="86" r="2.5" fill="#28292a"/><path d="M181 88v4" stroke="#28292a" stroke-width="2.6"/>
<path d="M181 51v5m0 48v5m-29-29h5m48 0h5" stroke="#9aecdc" stroke-width="2.3" stroke-linecap="round"/>
<path d="M119 62h10m-10 8h10m-10 8h10m104-16h10m-10 8h10m-10 8h10" stroke="#699393" stroke-width="1.3"/>
</g>"""),
    "pdfkaruvi": (
        "#e89b82",
        """<g>
<path d="M113 31h72l26 23v69h-98z" fill="#5c3d35" stroke="#c18364" stroke-width="2"/><path d="M127 24h72l26 23v69h-98z" fill="#74898b" stroke="#d1b89b" stroke-width="2"/>
<path d="M143 19h70l23 23v66h-93z" fill="url(#paper)" stroke="#ead9bc" stroke-width="2"/><path d="M213 19v24h23" fill="#ceb18f" stroke="#ac9278" stroke-width="1.5"/>
<rect x="151" y="53" width="62" height="26" rx="4" fill="#a4503e" stroke="#d17d65"/>
<text x="182" y="71" fill="#fff0dc" font-family="Arial,sans-serif" font-weight="bold" font-size="16" text-anchor="middle">PDF</text>
<path d="M153 89h54m-54 7h45" stroke="#7f715e" stroke-width="2" stroke-linecap="round"/>
<circle cx="226" cy="102" r="23" fill="#263d42" stroke="#d6ae80" stroke-width="2"/>
<path d="M212 102h27m-7-7 7 7-7 7m-20-13 7-7m-7 7h7m0-7v7" stroke="#83dbcb" stroke-width="2.3" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
</g>"""),
    "indiadle": (
        "#a9c888",
        """<g>
<rect x="101" y="28" width="158" height="96" rx="8" fill="#152328" stroke="#b78b61" stroke-width="2"/>
<rect x="108" y="35" width="144" height="82" rx="4" fill="#202f32" stroke="#698480"/>
<g stroke="#162427" stroke-width="1.2" stroke-linejoin="round"><path d="M115 44l29-4 15 20-13 20-31-8z" fill="#d8c4a2"/><path d="M144 40l34 4 8 25-27-9z" fill="#b89168"/><path d="M178 44l32-3 10 21-34 7z" fill="#926746"/><path d="M210 41l34 8-1 28-23-15z" fill="#72513a"/><path d="M115 72l31 8 5 28-36 3z" fill="#917456"/><path d="M146 80l13-20 27 9-3 25-32 14z" fill="#bd956b"/><path d="M186 69l34-7-6 30-31 2z" fill="#598a62"/><path d="M220 62l23 15 1 34-30-19z" fill="#ccb18a"/><path d="M151 108l32-14 31-2 30 19z" fill="#a0764c"/></g>
<path d="M207 41c-10 0-18 8-18 18 0 13 18 25 18 25s18-12 18-25c0-10-8-18-18-18z" fill="url(#gold)" stroke="#f0c894" stroke-width="1.5"/><circle cx="207" cy="59" r="6" fill="#293b35" stroke="#b0d6a0" stroke-width="1.5"/>
<circle cx="120" cy="41" r="3" fill="#83bd90"/>
</g>""")
}

for name, (accent, art) in product_stickers.items():
    frame = (
        '<rect x="3" y="3" width="354" height="140" rx="15" fill="url(#frame)" stroke="#e0ab78" stroke-width="1.5"/>'
        '<rect x="9" y="9" width="342" height="128" rx="11" fill="url(#inset)" stroke="#1b2124" stroke-width="2"/>'
        '<rect x="10" y="10" width="340" height="126" rx="10" fill="url(#grain)"/>'
        f'<path d="M32 33V113 M328 33V113" stroke="{accent}" stroke-opacity=".8" stroke-width="3" stroke-linecap="round"/>'
        f'<path d="M38 34V112 M322 34V112" stroke="{accent}" stroke-opacity=".2" stroke-width="1.5"/>'
    )
    for x in (18,342):
        for y in (18,128):
            frame += f'<circle cx="{x}" cy="{y}" r="3.7" fill="#172126" stroke="#c79160"/><path d="M{x-1.7} {y}h3.4" stroke="#d9b18a" stroke-width=".8"/>'
    frame += art
    (ROOT / "assets" / "shipped" / f"{name}.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 146">{PRODUCT_DEFS}{frame}</svg>',
        encoding="utf-8",
    )
