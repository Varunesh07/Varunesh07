"""Fetch GitHub's contribution calendar and atomically render a 52-week contribution turbine."""
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
import argparse
import json
import math
import os
import sys
import tempfile
import urllib.request
import xml.etree.ElementTree as ET

OUTPUT = Path(__file__).resolve().parents[1] / "assets/power-core/turbine-engine.svg"
QUERY = """query($login:String!, $from:DateTime!, $to:DateTime!) {
 user(login:$login) { contributionsCollection(from:$from,to:$to) {
 contributionCalendar { weeks { contributionDays { date contributionCount } } }
 } } }"""

def fetch(login, token):
    if not token:
        raise ValueError("POWER_CORE_TOKEN is required")
    end = datetime.now(timezone.utc)
    start = end - timedelta(days=363)
    start = start.replace(hour=0, minute=0, second=0, microsecond=0)
    payload = json.dumps({"query": QUERY, "variables": {"login": login,
        "from": start.isoformat(), "to": end.isoformat()}}).encode()
    req = urllib.request.Request("https://api.github.com/graphql", data=payload,
        headers={"Authorization": "Bearer " + token, "Content-Type": "application/json",
                 "User-Agent": "Infinite-Machine-Power-Core"})
    with urllib.request.urlopen(req, timeout=30) as response:
        data = json.load(response)
    if data.get("errors"):
        raise ValueError("GitHub GraphQL returned errors")
    weeks = data["data"]["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]
    days = {}
    for week in weeks:
        for day in week["contributionDays"]:
            count = day["contributionCount"]
            if type(count) is not int or count < 0 or day["date"] in days:
                raise ValueError("Invalid calendar day")
            days[day["date"]] = count
    dates = [(start+timedelta(days=i)).date().isoformat() for i in range(364)]
    if any(date not in days for date in dates):
        raise ValueError("Incomplete contribution calendar")
    counts = [days[date] for date in dates]
    return [counts[i:i+7] for i in range(0,364,7)], dates[0], dates[-1]

CX, CY = 257, 248

def point(radius, angle):
    radians = math.radians(angle - 90)
    return f"{CX + radius*math.cos(radians):.2f},{CY + radius*math.sin(radians):.2f}"

def circle(radius, fill, stroke="none", width=1):
    return f'<circle cx="{CX}" cy="{CY}" r="{radius}" fill="{fill}" stroke="{stroke}" stroke-width="{width}"/>'

def label(x, y, value, size=13, color="#acb9bc", weight="normal", align="start"):
    return f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" font-weight="{weight}" text-anchor="{align}" font-family="Segoe UI, Arial, sans-serif">{value}</text>'

def render(weeks=None, start="", end=""):
    pending = weeks is None
    if pending:
        weeks = [(0, [False] * 7)] * 52
    if len(weeks) != 52 or any(len(days) != 7 or type(total) is not int or total < 0 for total, days in weeks):
        raise ValueError("Expected 52 weeks of validated contribution metrics")
    counts = [total for total, _ in weeks]
    positive = sorted(n for n in counts if n)
    cap = positive[math.ceil(.9*len(positive))-1] if positive else 1
    active_days = sum(sum(days) for _, days in weeks)
    total = sum(counts)
    active_weeks = sum(n > 0 for n in counts)
    peak = max(counts)
    step = 360/52
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 500" role="img">',
        '<title>Infinite Machine turbine engine — GitHub contribution activity</title>',
        '<desc>52 curved blades represent consecutive weeks. Higher weekly contribution volume increases teal illumination; seven amber rim indicators per blade indicate active days. The right display summarizes the same actual contribution data.</desc>',
        '''<defs>
        <linearGradient id="housing" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#303840"/><stop offset=".35" stop-color="#151b21"/><stop offset=".7" stop-color="#0b1116"/><stop offset="1" stop-color="#263037"/></linearGradient>
        <linearGradient id="edge" x1="0" y1="0" x2=".2" y2="1"><stop stop-color="#e5ad71"/><stop offset=".24" stop-color="#784627"/><stop offset=".55" stop-color="#322a28"/><stop offset=".82" stop-color="#ba7b48"/><stop offset="1" stop-color="#3b2923"/></linearGradient>
        <radialGradient id="well"><stop stop-color="#151b20"/><stop offset=".45" stop-color="#0a1014"/><stop offset=".75" stop-color="#222a2d"/><stop offset="1" stop-color="#0b0e10"/></radialGradient>
        <radialGradient id="hub"><stop stop-color="#b9b7a3"/><stop offset=".16" stop-color="#636961"/><stop offset=".45" stop-color="#313b3c"/><stop offset=".7" stop-color="#151a1b"/><stop offset=".88" stop-color="#b18b5c"/><stop offset="1" stop-color="#372c24"/></radialGradient>
        <linearGradient id="panel" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#222c2f"/><stop offset=".2" stop-color="#101b1e"/><stop offset="1" stop-color="#081316"/></linearGradient>
        <linearGradient id="ramp"><stop stop-color="#303a3e"/><stop offset=".25" stop-color="#336b6d"/><stop offset=".65" stop-color="#40b5af"/><stop offset="1" stop-color="#a2f9e7"/></linearGradient>
        <pattern id="texture" width="4" height="4" patternUnits="userSpaceOnUse"><path d="M0 0h4" stroke="#cbd4d7" stroke-opacity=".035" stroke-width=".5"/></pattern>
        </defs>''',
        '<rect x="2" y="2" width="876" height="496" rx="17" fill="url(#housing)" stroke="#9c6946" stroke-width="2"/>',
        '<rect x="9" y="9" width="862" height="482" rx="12" fill="url(#texture)" stroke="#3b4548"/>',
        '<path d="M495 24V476" stroke="#654c3c" stroke-width="2"/><path d="M500 24V476" stroke="#080c10" stroke-width="3"/>',
    ]
    for x in (20,860):
        for y in (20,480):
            svg += [f'<circle cx="{x}" cy="{y}" r="5" fill="#151a1d" stroke="#b68b65" stroke-width="1.5"/>',
                    f'<path d="M{x-2.5} {y}h5" stroke="#b68b65" stroke-width="1.3"/>']
    # Metal rings, rotor recess and dark inner stator.
    svg += [circle(224,"#121619","#080c0e",5), circle(216,"url(#edge)","#bc956b",1),
            circle(207,"#161d22","#101416",5), circle(201,"url(#well)","#657176",1.3),
            circle(185,"#141b1e","#906543",1.8), circle(181,"url(#well)")]
    for i in range(24):
        a = i*15
        x,y = map(float,point(212,a).split(","))
        svg.append(f'<circle cx="{x}" cy="{y}" r="3.1" fill="#35291f" stroke="#e0ad77" stroke-width=".8"/>')
        svg.append(f'<path d="M{x-1.5} {y}h3" stroke="#c99765" stroke-width=".8"/>')
    # Each curved blade sweeps backward as it travels inward. Teal edge communicates intensity.
    for i,(count, days) in enumerate(weeks):
        a=i*step
        intensity=min(1,math.log1p(count)/math.log1p(cap)) if count else 0
        highlight = f"rgb({int(50+120*intensity)},{int(66+185*intensity)},{int(68+165*intensity)})"
        middle = f"rgb({int(42+20*intensity)},{int(52+78*intensity)},{int(55+75*intensity)})"
        gid=f"blade{i}"
        d=f"M {point(179,a-2.7)} Q {point(130,a+4)} {point(71,a+26)} L {point(71,a+31.6)} Q {point(136,a+9.2)} {point(179,a+2.7)} Z"
        # Seven tiny lights in a radial line lie in the rim directly beyond this blade.
        if pending:
            title = f"Week {i+1}: awaiting GitHub data"
        else:
            week_start = date.fromisoformat(start) + timedelta(days=i*7)
            title = f"{week_start.isoformat()} – {(week_start+timedelta(days=6)).isoformat()}: {count} contributions, {sum(days)} active days"
        svg.append(f'<g><title>{title}</title>')
        svg.append(f'<defs><linearGradient id="{gid}" x1="0" y1="1" x2="1" y2="0"><stop stop-color="#11191d"/><stop offset=".45" stop-color="{middle}"/><stop offset=".76" stop-color="{highlight}"/><stop offset="1" stop-color="#28353a"/></linearGradient></defs>')
        svg.append(f'<path d="{d}" fill="url(#{gid})" stroke="#0a1114" stroke-width=".9"/>')
        svg.append(f'<path d="M {point(176,a-1.9)} Q {point(130,a+4.6)} {point(74,a+26.7)}" fill="none" stroke="{highlight}" stroke-width="{1.2+intensity:.2f}" stroke-linecap="round"/>')
        for j,active in enumerate(days):
            x,y=map(float,point(188+j*2,a).split(","))
            svg.append(f'<circle cx="{x}" cy="{y}" r="{1.05 if active else .7}" fill="{"#f6b976" if active else "#3d484a"}"/>')
        svg.append('</g>')
    svg += [circle(68,"url(#edge)","#181618",3),circle(62,"url(#hub)","#8e795d",1.3),circle(47,"#2b3738","#141c20",2),circle(36,"url(#hub)","#929280",1.4),circle(24,"#131e20","#c0945a",1.6)]
    for i in range(6):
        x,y=map(float,point(54,i*60).split(","))
        svg.append(f'<circle cx="{x}" cy="{y}" r="4.1" fill="#0d1417" stroke="#af8c65"/>')
        svg.append(f'<path d="M{x-1.8} {y}h3.6" stroke="#967b58"/>')
    svg += [label(CX,CY-3,"IM",15,"#dfbb8b","bold","middle"),label(CX,CY+10,"52",9,"#80c9c4","bold","middle")]
    # Small time alignment clue, above the twelve o'clock rim.
    svg += ['<path d="M257 13l-5 9h10z" fill="#ffc083"/>',
            '<rect x="529" y="26" width="319" height="42" rx="4" fill="#191f22" stroke="#a77952"/>',
            label(546,44,"INFINITE MACHINE",10,"#c9a278","bold"),
            label(546,59,"TURBINE ENGINE",18,"#f4c38f","bold"),
            '<rect x="529" y="81" width="319" height="153" rx="8" fill="url(#panel)" stroke="#58716c" stroke-width="1.6"/>',
            label(549,105,"TOTAL CONTRIBUTIONS",12,"#b6c6c7","bold"),
            label(548,175,"PENDING" if pending else f"{total:,}",42 if pending else 70,"#a8f6e5","bold"),
            label(550,213,"Awaiting GitHub contribution data" if pending else f"{start}  —  {end}",13,"#b8cbc6"),
            '<rect x="529" y="249" width="319" height="95" rx="6" fill="#151d22" stroke="#493c33"/>']
    for j,(value,name) in enumerate([(active_weeks,"ACTIVE WEEKS"),(active_days,"ACTIVE DAYS"),(peak,"PEAK WEEK")]):
        x=582+j*106
        if j: svg.append(f'<path d="M{x-53} 261v71" stroke="#384247"/>')
        svg += [label(x,291,"—" if pending else str(value),28,"#f0bd8a","bold","middle"),label(x,318,name,10,"#adbbbf","bold","middle")]
    svg += [label(530,369,"WEEKLY CONTRIBUTION VOLUME",11,"#b5c0c4","bold"),
            '<rect x="530" y="379" width="318" height="12" rx="3" fill="url(#ramp)" stroke="#526164"/>',
            label(530,408,"0",11,"#9eaeb3"),label(848,408,"Volume unavailable" if pending else f"{cap}+ contributions",11,"#9eaeb3",align="end"),
            '<circle cx="536" cy="429" r="3.5" fill="#f6b976"/>',label(547,433,"Active day indicator",12,"#e2c49e"),
            label(530,454,"52 blades · oldest to newest clockwise",12,"#acbabc"),
            label(530,472,"Awaiting first successful update" if pending else "Contribution snapshot from GitHub",11,"#83969b"),
            '</svg>']
    return "\n".join(svg)

def save(svg, output):
    ET.fromstring(svg)
    output.parent.mkdir(parents=True, exist_ok=True)
    tmp = None
    try:
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=output.parent, delete=False) as f:
            tmp = Path(f.name)
            f.write(svg)
        os.replace(tmp, output)
    finally:
        if tmp and tmp.exists():
            tmp.unlink()

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--login",default="Varunesh07")
    parser.add_argument("--output",type=Path,default=OUTPUT)
    parser.add_argument("--pending",action="store_true")
    args=parser.parse_args()
    try:
        if args.pending:
            if args.output.exists():
                raise ValueError("Pending mode will not replace an existing image")
            svg=render()
        else:
            weeks, start, end = fetch(args.login, os.environ.get("POWER_CORE_TOKEN"))
            metrics = [(sum(week), [count > 0 for count in week]) for week in weeks]
            svg = render(metrics, start, end)
        save(svg,args.output)
    except Exception as error:
        print(f"Power Core update failed ({type(error).__name__}); previous output preserved.",file=sys.stderr)
        return 1
    return 0

if __name__=="__main__":
    sys.exit(main())

