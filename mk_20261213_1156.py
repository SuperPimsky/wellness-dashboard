import json,subprocess,datetime as dt
raw="12-12 84.785|12-11 84.484|12-10 84.416|12-08 86.044|12-07 85.771|12-06 84.84|12-04 84.539|12-03 84.114|12-02 84.717|12-01 85.36|11-30 86.127|11-28 86.414|11-26 84.429|11-24 84.867|11-23 85.73|11-22 84.607|11-20 83.553|11-19 83.854|11-18 83.649|11-17 84.279|11-16 84.21|11-14 84.648|11-13 84.593|11-12 85.155|11-11 84.799|11-10 84.785|11-09 85.059|11-08 84.833|11-07 85.853|11-06 84.73|11-05 84.854|11-04 84.388|11-03 83.882|11-02 84.019|11-01 83.745|10-31 84.416|10-30 84.785|10-28 85.073"
kg={}
for p in raw.split('|'):
    d,v=p.split();kg[dt.date(2026,int(d[:2]),int(d[3:]))]=float(v)*2.20462
day=min(kg);end=dt.date(2026,12,13);last=None;tr=[]
while day<=end:
    last=kg.get(day,last)
    tr.append(last if not tr else tr[-1]+0.1*(last-tr[-1]))
    day+=dt.timedelta(1)
t=tr[-1];rate=(t-tr[-15])/14*7
proj="not on current pace";on=False
if rate<-0.1:
    p=end+dt.timedelta(days=(t-155)/(-rate)*7);proj=p.isoformat();on=p<=dt.date(2027,6,1)
d={"date":"2026-12-13",
"focus":f"Readiness 82, sleep 73 (sleep latency was poor) — recovery isn't the constraint. Weight is: trend {t:.1f} lb, {rate:+.2f} lb/wk over 14 days, so 155 by June isn't on pace. Last lift was Dec 6 (7 days ago); lift today.",
"readiness":{"score":82,"trend":[74,69,77,81,88,81,81,82],"contributors":{"activity_balance":89,"body_temperature":100,"hrv_balance":81,"previous_day_activity":44,"previous_night":67,"recovery_index":100,"resting_heart_rate":67,"sleep_balance":68,"sleep_regularity":82}},
"sleep":{"score":73,"trend":[82,68,73,73,75,80,90,73],"contributors":{"deep_sleep":96,"efficiency":74,"latency":4,"rem_sleep":73,"restfulness":74,"timing":99,"total_sleep":77}},
"nutrition":{"calories_logged":0,"calories_target":1752.9,"protein_logged":0,"protein_target":150,"water_logged":0,"water_target":125},
"training":{"sessions_7d":1,"last_workout":{"date":"2026-12-06","title":"Full Body 1"}},
"weight":{"latest":186.9,"prior":round(kg[dt.date(2026,11,28)],1),"unit":"lb"},
"trend":{"trend_weight":round(t,1),"weekly_rate_lb":round(rate,2),"goal_weight":155,"goal_date":"2027-06-01","projected_goal_date":proj,"on_pace":on,"note":"EMA trend (alpha 0.1) over 45 days of Withings weigh-ins."},
"streak":{"current_streak":24,"status":"Push","message":"Readiness 82, sleep 73 and a week since your last lift — body's ready, so lift today. The rest days this week were the right call and the streak holds at 24."}}
print(t,rate,proj)
subprocess.run(["python3","build_dashboard.py",json.dumps(d)],check=True)
