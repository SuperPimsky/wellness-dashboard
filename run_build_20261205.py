import json,subprocess,datetime as dt,re
src=open("run_build_20261204c.py").read()
w=dict(re.findall(r'\("(2026-\d\d-\d\d)",([\d.]+)\)',src))
w={k:float(v) for k,v in w.items()}
d=dt.date(2026,10,20);last=None;t=[]
while d<=dt.date(2026,12,5):
    k=d.isoformat()
    if k in w:last=w[k]
    a=last*2.20462
    t.append(a if not t else t[-1]+0.1*(a-t[-1]));d+=dt.timedelta(1)
rate=(t[-1]-t[-15])/14*7
print(t[-1],t[-15],rate)
P=json.load(open("cron_payload_20261204c.json"))
P["date"]="2026-12-05"
P["nutrition"].update(calories_logged=0,protein_logged=0,water_logged=0)
P["trend"].update(trend_weight=round(t[-1],1),weekly_rate_lb=round(rate,2),projected_goal_date="not on current pace",on_pace=False,note="EMA trend roughly flat over 14 days; goal needs ~1 lb/wk.")
P["focus"]=f"9 days since your last lift (11/26) with readiness 77 and sleep 82 — body's ready, get a session in today. Weight trend {t[-1]:.1f} lb ({rate:+.2f} lb/wk) is still short of the ~1 lb/wk the June goal needs."
P["streak"]["message"]="Readiness 77 and sleep 82 — body's ready for a real session today; the streak is intact, so just pick it back up."
json.dump(P,open("cron_payload_20261205.json","w"))
r=subprocess.run(["python3","build_dashboard.py",json.dumps(P)],capture_output=True,text=True)
print(r.returncode,r.stdout[-200:],r.stderr[-300:])
