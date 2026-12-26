"""Fetch GitHub's contribution calendar and atomically render a 52-week reactor."""
from datetime import datetime, timedelta, timezone
from pathlib import Path
import argparse
import json
import math
import os
import sys
import tempfile
import urllib.request
import xml.etree.ElementTree as ET

OUTPUT = Path(__file__).resolve().parents[1] / "assets/power-core/power-core-live.svg"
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

def render(weeks=None, start="", end=""):
    pending = weeks is None
    if pending:
        weeks = [[0]*7 for _ in range(52)]
    if len(weeks) != 52 or any(len(w)!=7 or any(type(n) is not int or n<0 for n in w) for w in weeks):
        raise ValueError("Expected 52 seven-day periods")
    volumes = [sum(w) for w in weeks]
    positive = sorted(v for v in volumes if v)
    cap = positive[math.ceil(.9*len(positive))-1] if positive else 1
    root = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 440" role="img">',
       '<title>Power Core contribution reactor</title>',
       '<desc>52 rolling seven-day segments. Cyan intensity encodes contribution count; seven dots indicate active days. Pending data is shown without counts.</desc>',
       '<defs><radialGradient id="body"><stop stop-color="#34434a"/><stop offset="1" stop-color="#11171b"/></radialGradient><radialGradient id="core"><stop stop-color="#b2ffef"/><stop offset=".35" stop-color="#299c9b"/><stop offset="1" stop-color="#0b282d"/></radialGradient><linearGradient id="metal"><stop stop-color="#593623"/><stop offset=".5" stop-color="#e4a56a"/><stop offset="1" stop-color="#513223"/></linearGradient></defs>',
       '<rect x="2" y="2" width="876" height="436" rx="12" fill="url(#body)" stroke="#965e3b" stroke-width="3"/>']
    for y in (112,220,328):
        root.append(f'<path d="M0 {y} H195 M685 {y} H880" stroke="#100e0d" stroke-width="26"/><path d="M0 {y} H195 M685 {y} H880" stroke="#a76a42" stroke-width="19"/><path d="M0 {y} H195 M685 {y} H880" stroke="#6fcbc5" stroke-width="2" stroke-dasharray="12 12"/>')
    for radius,color,width in [(201,"#b37c4b",5),(194,"#121719",7),(158,"#b37c4b",4),(105,"#77523a",9),(88,"#18282c",5)]:
        root.append(f'<circle cx="440" cy="220" r="{radius}" fill="#182125" stroke="{color}" stroke-width="{width}"/>')
    for i,week in enumerate(weeks):
        angle = i*360/52
        intensity = min(1,math.log1p(volumes[i])/math.log1p(cap))
        color = "#273438" if not volumes[i] else f"rgb({int(43+62*intensity)},{int(92+157*intensity)},{int(94+144*intensity)})"
        root.append(f'<g transform="rotate({angle:.5f} 440 220)"><title>Week {i+1}: {"pending" if pending else str(volumes[i])+" contributions"}</title><rect x="432" y="34" width="16" height="26" rx="3" fill="{color}" stroke="#7f6147" stroke-width=".7"/>')
        for j,count in enumerate(week):
            x=427+j*4.3
            root.append(f'<circle cx="{x:.1f}" cy="71" r="1.65" fill="{"#eac18c" if count else "#344449"}"/>')
        root.append('</g>')
    root.append('<circle cx="440" cy="220" r="82" fill="url(#core)" stroke="#b78b61" stroke-width="4"/><rect x="366" y="181" width="148" height="79" rx="7" fill="#081c20" stroke="#88ccc5" stroke-width="2"/>')
    total="PENDING" if pending else f"{sum(volumes):,}"
    status="AWAITING GITHUB DATA" if pending else f"{start} / {end}"
    root.append(f'<g font-family="monospace" text-anchor="middle"><text x="440" y="199" fill="#b5d5d5" font-size="10">CONTRIBUTIONS</text><text x="440" y="230" font-size="27" font-weight="bold" fill="#a2f6e8">{total}</text><text x="440" y="248" fill="#dec294" font-size="9">52 WEEKS</text><text x="440" y="320" fill="#ddbd92" font-size="10">{status}</text><text x="110" y="46" fill="#e6b07e" font-size="16">POWER CORE</text><text x="110" y="64" font-size="10" fill="#9fbfc3">CONTRIBUTION REACTOR</text><text x="770" y="46" fill="#e6b07e" font-size="12">WEEKLY ACTIVITY</text><text x="770" y="65" fill="#a3d9d4" font-size="10">DIM → BRIGHT</text><circle cx="733" cy="382" r="4" fill="#eac18c"/><text x="780" y="386" fill="#d3c6b2" font-size="10">ACTIVE DAY</text><text x="105" y="386" fill="#a3d9d4" font-size="10">CLOCKWISE → NEWER</text></g></svg>')
    return "\n".join(root)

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
            svg=render(*fetch(args.login,os.environ.get("POWER_CORE_TOKEN")))
        save(svg,args.output)
    except Exception as error:
        print(f"Power Core update failed ({type(error).__name__}); previous output preserved.",file=sys.stderr)
        return 1
    return 0

if __name__=="__main__":
    sys.exit(main())

