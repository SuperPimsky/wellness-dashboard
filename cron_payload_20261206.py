import json,subprocess,datetime as dt
P=json.load(open("cron_payload_20261205f.json"))
m={"2026-12-04":84.539,"2026-12-03":84.114,"2026-12-02":84.717,"2026-12-01":85.36,"2026-11-30":86.127,"2026-11-28":86.414,"2026-11-26":84.429,"2026-11-24":84.867,"2026-11-23":85.73,"2026-11-22":84.607,"2026-11-20":83.553,"2026-11-19":83.854,"2026-11-18":83.649,"2026-11-17":84.279,"2026-11-16":84.21,"2026-11-14":84.648,"2026-11-13":84.593,"2026-11-12":85.155,"2026-11-11":84.799,"2026-11-10":84.785,"2026-11-09":85.059,"2026-11-08":84.963,"2026-11-07":85.853,"2026-11-06":84.73,"2026-11-05":84.854,"2026-11-04":84.388,"2026-11-03":83.882,"2026-11-02":84.019,"2026-11-01":83.745,"2026-10-31":84.416,"2026-10-30":84.785,"2026-10-28":85.073,"2026-10-27":85.593,"2026-10-25":85.825,"2026-10-24":86.332,"2026-10-23":85.456,"2026-10-22":86.031}
d=dt.date(2026,10,22);end=dt.date(2026,12,6);last=None;t=None;ts=[]
while d<=end:
    k=d.isoformat()
    if k in m:last=m[k]*2.20462
    if t is None:t=last
    else:t=t+0.1*(last-t)
    ts.append(t);d+=dt.timedelta(1)
tt=ts[-1];t14=ts[-15];rate=(tt-t14)/14*7
print(tt,t14,rate)
P["date"]="2026-12-06"
P["readiness"]["trend"]=[75,81,81,72,80,77,73,73]
P["readiness"]["trend"]=[87,75,81,81,72,80,77,73]
P["nutrition"].update(calories_logged=0,protein_logged=0,water_logged=0)
P["training"]={"sessions_7d":0,"last_workout":{"date":"2026-11-26","title":P["training"]["last_workout"]["title"]}}
P["weight"]={"latest":186.4,"prior":round(m["2026-11-20"]*2.20462,1),"unit":"lb"}
P["trend"].update(trend_weight=round(tt,1),weekly_rate_lb=round(rate,2))
P["trend"]["projected_goal_date"]="not on current pace";P["trend"]["on_pace"]=False
P["focus"]=f"Readiness 73 and sleep 87 say you're recovered, but there's no Hevy session since 11/26 (10 days). Trend weight {tt:.1f} lb ({rate:+.2f} lb/wk) is flat against the 155 goal. Get a moderate session in today."
P["streak"]["message"]="Sleep 87 and readiness 73: the body's ready, so a moderate session fits today. The streak holds; the rest days were the right call, now pick it back up."
json.dump(P,open("cron_payload_20261206.json","w"))
r=subprocess.run(["python3","build_dashboard.py",json.dumps(P)],capture_output=True,text=True);print(r.stdout[-200:],r.stderr[-200:])
