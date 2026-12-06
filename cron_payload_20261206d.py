import json,subprocess,datetime as dt
raw="""12-06 84.84|12-04 84.539|12-03 84.114|12-02 84.717|12-01 85.36|11-30 86.127|11-28 86.414|11-26 84.429|11-24 84.867|11-23 85.73|11-22 84.607|11-20 83.553|11-19 83.854|11-18 83.649|11-17 84.279|11-16 84.21|11-14 84.648|11-13 84.593|11-12 85.155|11-11 84.799|11-10 84.785|11-09 85.059|11-08 84.963|11-07 85.853|11-06 84.73|11-05 84.854|11-04 84.388|11-03 83.882|11-02 84.019|11-01 83.745|10-31 84.416|10-30 84.785|10-28 85.073|10-27 85.593|10-25 85.825|10-24 86.332|10-23 85.456|10-22 86.031"""
w={}
for p in raw.split("|"):
    d,v=p.split();w[dt.date(2026,int(d[:2]),int(d[3:]))]=float(v)*2.20462
days=[];d=min(w)
while d<=dt.date(2026,12,6):days.append(d);d+=dt.timedelta(1)
last=None;act=[]
for d in days:
    last=w.get(d,last);act.append(last)
t=[act[0]]
for a in act[1:]:t.append(t[-1]+0.1*(a-t[-1]))
tw=t[-1];rate=(t[-1]-t[-15])/14*7
print(tw,rate)
if rate<-0.15:
    wk=(tw-155)/-rate;proj=(dt.date(2026,12,6)+dt.timedelta(weeks=wk)).isoformat();on=proj<="2027-06-01"
else: proj="not on current pace";on=False
rd=[75,81,81,72,80,77,73,74];sl=[82,77,66,66,78,82,87,82]
P={"date":"2026-12-06","focus":f"Recovery is fine (readiness 74, sleep 82) and you lifted today. The issue is the scale: trend weight {tw:.1f} lb, moving {rate:+.2f} lb/wk, so the 155 lb by June pace needs a real deficit. Hit the {1753:.0f} kcal target and 150 g protein tonight.",
"readiness":{"score":74,"trend":rd,"contributors":{"activity_balance":88,"body_temperature":86,"hrv_balance":76,"previous_day_activity":42,"previous_night":88,"recovery_index":73,"resting_heart_rate":75,"sleep_balance":70,"sleep_regularity":77}},
"sleep":{"score":82,"trend":sl,"contributors":{"deep_sleep":96,"efficiency":93,"latency":75,"rem_sleep":78,"restfulness":68,"timing":63,"total_sleep":89}},
"nutrition":{"calories_logged":154.16,"calories_target":1752.91,"protein_logged":16.54,"protein_target":150,"water_logged":15.24,"water_target":125},
"training":{"sessions_7d":1,"last_workout":{"date":"2026-12-06","title":"Full Body 1"}},
"weight":{"latest":187.0,"prior":round(act[-15],1),"unit":"lb"},
"trend":{"trend_weight":round(tw,1),"weekly_rate_lb":round(rate,2),"goal_weight":155,"goal_date":"2027-06-01","projected_goal_date":proj,"on_pace":on,"note":"EMA trend (Happy Scale-style, 0.1 smoothing) over 45 days of Withings weigh-ins."},
"streak":{"current_streak":23,"status":"Light","message":"Full-body session done today after a 10-day gap in lifting, and readiness is solid. Easy day tomorrow is the right call; the streak holds."}}
json.dump(P,open("cron_payload_20261206d.json","w"))
print(subprocess.run(["python3","build_dashboard.py",json.dumps(P)],capture_output=True,text=True))
