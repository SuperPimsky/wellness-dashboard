import json,subprocess,datetime as dt
w={"2026-12-07":85.771,"2026-12-06":84.84,"2026-12-04":84.539,"2026-12-03":84.114,"2026-12-02":84.717,"2026-12-01":85.36,"2026-11-30":86.127,"2026-11-28":86.414,"2026-11-26":84.429,"2026-11-24":84.867,"2026-11-23":85.73,"2026-11-22":84.607,"2026-11-20":83.553,"2026-11-19":83.854,"2026-11-18":83.649,"2026-11-17":84.279,"2026-11-16":84.21,"2026-11-14":84.648,"2026-11-13":84.593,"2026-11-12":85.155,"2026-11-11":84.799,"2026-11-10":84.785,"2026-11-09":85.059,"2026-11-08":84.703,"2026-11-07":85.853,"2026-11-06":84.73,"2026-11-05":84.854,"2026-11-04":84.388,"2026-11-03":83.882,"2026-11-02":84.019,"2026-11-01":83.745,"2026-10-31":84.416,"2026-10-30":84.785,"2026-10-28":85.073,"2026-10-27":85.593,"2026-10-25":85.825,"2026-10-24":86.332,"2026-10-23":85.456}
d=dt.date(2026,10,23);last=None;t=[]
while d<=dt.date(2026,12,7):
    k=d.isoformat()
    if k in w:last=w[k]
    a=last*2.20462
    t.append(a if not t else t[-1]+0.1*(a-t[-1]));d+=dt.timedelta(1)
rate=(t[-1]-t[-15])/14*7
print(t[-1],rate)
P=json.load(open("cron_payload_20261207e.json"))
P["date"]="2026-12-08"
P["nutrition"]={"calories_logged":0,"calories_target":1752.91,"protein_logged":0,"protein_target":150,"water_logged":0,"water_target":125}
P["weight"]={"latest":189.1,"prior":189.0,"unit":"lb"}
P["trend"].update(trend_weight=round(t[-1],1),weekly_rate_lb=round(rate,2),projected_goal_date="not on current pace",on_pace=False)
P["focus"]="Readiness 69 and sleep 68 (short night, total-sleep score 32): keep today easy. The bigger gap is the scale: trend weight %.1f lb, %+.2f lb/wk, against a 155 lb June goal that needs about -1 lb/wk. Nothing logged yet today; target is 1753 kcal and 150 g protein."%(t[-1],rate)
json.dump(P,open("cron_payload_20261208.json","w"))
r=subprocess.run(["python3","build_dashboard.py",json.dumps(P)],capture_output=True,text=True);print(r.stdout[-200:],r.stderr[-200:])
