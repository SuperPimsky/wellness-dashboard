import json,subprocess,datetime as dt
P=json.load(open("cron_payload_20261205c.json"))
src=open("run_build_20261205b.py").read()
import re
raw=re.search(r'raw="""(.*?)"""',src,re.S).group(1)
w={l.split()[0]:float(l.split()[1]) for l in raw.splitlines()}
print(len(w),max(w))
w["2026-12-04"]=84.539
d=dt.date(2026,10,20);end=dt.date(2026,12,5);last=None;t=[]
while d<=end:
    k=d.isoformat()
    if k in w:last=w[k]*2.20462
    t.append(last if not t else t[-1]+0.1*(last-t[-1]));d+=dt.timedelta(1)
tw=t[-1];rate=(t[-1]-t[-15])/14*7;print(tw,rate)
P["nutrition"].update(calories_logged=577.45,protein_logged=48.71,water_logged=15.24)
P["trend"].update(trend_weight=round(tw,1),weekly_rate_lb=round(rate,2))
P["focus"]=f"Recovery is fine today (readiness 73, sleep 87), so the issue is the gap: no Hevy session since 11/26 (9 days) while trend weight sits at {tw:.1f} lb, flat-to-up ({rate:+.2f} lb/wk) against the 155 goal. Get a moderate session in today."
json.dump(P,open("cron_payload_20261205d.json","w"))
r=subprocess.run(["python3","build_dashboard.py",json.dumps(P)],capture_output=True,text=True);print(r.stdout[-300:],r.stderr[-300:])
