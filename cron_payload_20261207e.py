import json,subprocess,datetime as dt
prev=json.load(open('cron_payload_20261207d.json'))
w={"2026-12-07":85.771,"2026-12-06":84.84,"2026-12-04":84.539,"2026-12-03":84.114,"2026-12-02":84.717,"2026-12-01":85.36,"2026-11-30":86.127,"2026-11-28":86.414,"2026-11-26":84.429,"2026-11-24":84.867,"2026-11-23":85.73,"2026-11-22":84.607,"2026-11-20":83.553,"2026-11-19":83.854,"2026-11-18":83.649,"2026-11-17":84.279,"2026-11-16":84.21,"2026-11-14":84.648,"2026-11-13":84.593,"2026-11-12":85.155,"2026-11-11":84.799,"2026-11-10":84.785,"2026-11-09":85.059,"2026-11-08":84.833,"2026-11-07":85.853,"2026-11-06":84.73,"2026-11-05":84.854,"2026-11-04":84.388,"2026-11-03":83.882,"2026-11-02":84.019,"2026-11-01":83.745,"2026-10-31":84.416,"2026-10-30":84.785,"2026-10-28":85.073,"2026-10-27":85.593,"2026-10-25":85.825,"2026-10-24":86.332,"2026-10-23":85.456,"2026-10-22":86.031}
d=dt.date(2026,10,22);last=None;t=[]
while d<=dt.date(2026,12,7):
    k=d.isoformat();last=w.get(k,last)*1 if k in w else last
    a=last*2.20462
    t.append(a if not t else t[-1]+0.1*(a-t[-1]));d+=dt.timedelta(1)
tw=round(t[-1],1);rate=round((t[-1]-t[-15])/14*7,2)
p=json.loads(json.dumps(prev))
p['trend'].update(trend_weight=tw,weekly_rate_lb=rate)
p['nutrition'].update(calories_logged=735.78,calories_target=1752.91,protein_logged=118.23,protein_target=150,water_logged=48.29,water_target=125)
p['weight']={"latest":189.1,"prior":round(w["2026-11-23"]*2.20462,1),"unit":"lb"}
if rate<-0.2:
    days=(tw-155)/(-rate)*7; pd=(dt.date(2026,12,7)+dt.timedelta(days)).isoformat()
    p['trend'].update(projected_goal_date=pd,on_pace=pd<="2027-06-01")
else: p['trend'].update(projected_goal_date="not on current pace",on_pace=False)
p['focus']=f"Short night (sleep 68, total-sleep score 32) and readiness 69 after yesterday's lift: keep today light. The bigger gap is the scale: trend {tw} lb, {rate:+.2f} lb/wk, vs the ~-1 lb/wk a 155 lb June goal needs. Today's 189.1 is a one-day bump."
json.dump(p,open('cron_payload_20261207e.json','w'))
print(tw,rate,p['trend'],p['readiness']['trend'],p['sleep']['trend'],p['training'])
subprocess.run(['python3','build_dashboard.py',json.dumps(p)],check=True)
