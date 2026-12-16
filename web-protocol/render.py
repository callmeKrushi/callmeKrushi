"""Render Web Protocol from real public GitHub contribution data."""
import datetime as dt
import html
import json
import os
import pathlib
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent
USER = "callmeKrushi"

def get_calendar():
    query = """query($login:String!){user(login:$login){contributionsCollection{contributionCalendar{weeks{contributionDays{date contributionCount weekday}}}}}}"""
    req = urllib.request.Request("https://api.github.com/graphql", data=json.dumps({"query":query,"variables":{"login":USER}}).encode(), headers={"Authorization":"Bearer "+os.environ["GH_TOKEN"],"Content-Type":"application/json","User-Agent":"web-protocol"})
    with urllib.request.urlopen(req, timeout=30) as response:
        result = json.load(response)
    if result.get("errors"):
        raise RuntimeError(str(result["errors"]))
    return result["data"]["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]

def render(weeks):
    if not weeks or len(weeks)>54:
        raise ValueError("Unexpected calendar length")
    cells, active, months = [], [], []
    colors = ["#1a2332","#493047","#92354c","#d6485b","#ff8190"]
    peak = max((d["contributionCount"] for w in weeks for d in w["contributionDays"]), default=0)
    last_month = None
    for i, week in enumerate(weeks):
        x = 43 + i*16.5
        first = week["contributionDays"][0]["date"]
        month = dt.date.fromisoformat(first).strftime("%b")
        if month != last_month:
            months.append(f'<text x="{x:.1f}" y="196" font-size="9" fill="#aabbd0">{month}</text>')
            last_month = month
        for day in week["contributionDays"]:
            n = day["contributionCount"]
            y = 203 + day["weekday"]*16
            level = min(4, 1 + (n-1)*4//max(peak,1)) if n else 0
            cells.append(f'<rect x="{x:.1f}" y="{y}" width="12" height="12" rx="2.5" fill="{colors[level]}"><title>{html.escape(day["date"])}: {n} contributions</title></rect>')
            if n:
                active.append((x+6,y+6,n))
    targets = sorted(active,key=lambda p:p[2],reverse=True)[:5]
    rings, lines = [], []
    for x,y,n in targets:
        rings.append(f'<g class="lock" fill="none" stroke="#7ad1ff"><circle cx="{x}" cy="{y}" r="11" stroke-dasharray="4 3"/><circle class="sense" cx="{x}" cy="{y}" r="23" stroke="#ff5064" stroke-width="2"/></g>')
    # Link a representative set of active days in chronological order.
    nodes = active[::max(1,len(active)//45)][:46]
    for a,b in zip(nodes,nodes[1:]):
        lines.append(f'<path class="net" d="M{a[0]} {a[1]} Q{(a[0]+b[0])/2} {min(a[1],b[1])-13} {b[0]} {b[1]}" stroke="#7fcaff" stroke-width="1.2" fill="none"/>')
    template = (ROOT/"contribution-template.svg").read_text()
    status = f"{sum(d['contributionCount'] for w in weeks for d in w['contributionDays'])} CONTRIBUTIONS"
    for key,value in {"MONTHS":"".join(months),"GRID":"".join(cells),"TARGETS":"".join(rings),"NETWORK":"".join(lines),"STATUS":status}.items():
        template = template.replace(f"<!--{key}-->",value)
    (ROOT/"contributions.svg").write_text(template)

if __name__ == "__main__":
    render(get_calendar())
