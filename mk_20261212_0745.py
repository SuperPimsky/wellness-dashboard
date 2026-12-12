import json,subprocess,datetime as dt
kg={}
raw="""12-11 84.484|12-10 84.416|12-08 86.044|12-07 85.771|12-06 84.84|12-04 84.539|12-03 84.114|12-02 84.717|12-01 85.36|11-30 86.127|11-28 86.414|11-26 84.429|11-24 84.867|11-23 85.73|11-22 84.607|11-20 83.553|11-19 83.854|11-18 83.649|11-17 84.279|11-16 84.21|11-14 84.648|11-13 84.593|11-12 85.155|11-11 84.799|11-10 84.785|11-09 85.059|11-08 84.833|11-07 85.853|11-06 84.73|11-05 84.854|11-04 84.388|11-03 83.882|11-02 84.019|11-01 83.745|10-31 84.416|10-30 84.785|10-28 85.073"""
for p in raw.split('|'):
    d,v=p.split();kg[dt.date(2026,int(d[:2]),int(d[3:]))]=float(v)*2.20462
day=min(kg);end=dt.date(2026,12,12);last=None;ser=[];tr=[]
while day<=end:
    last=kg.get(day,last);ser.append(last)
    tr.append(last if not tr else tr[-1]+0.1*(last-tr[-1]));day+=dt.timedelta(1)
t=tr[-1];rate=(t-tr[-15])/14*7
print(t,rate)
proj="not on current pace";on=False
if rate<-0.1:
    days=(t-155)/(-rate)*7;p=end+dt.timedelta(days=days);proj=p.isoformat();on=p<=dt.date(2027,6,1)
d={"date":"2026-12-12",
"focus":f"Readiness 81, sleep 80 — recovery isn't the constraint. Weight is: trend {t:.1f} lb, {rate:+.2f} lb/wk over 14 days, so 155 by June isn't on pace. Last lift was Dec 6 (6 days ago); train today and hold intake to the {1753} kcal target.",
"readiness":{"score":81,"trend":[73,74,69,77,81,88,81],"contributors":{"activity_balance":99,"body_temperature":97,"hrv_balance":76,"previous_day_activity":73,"previous_night":85,"recovery_index":72,"resting_heart_rate":92,"sleep_balance":67,"sleep_regularity":80}},
"sleep":{"score":80,"trend":[87,82,68,73,73,75,80],"contributors":{"deep_sleep":95,"efficiency":90,"latency":89,"rem_sleep":71,"restfulness":86,"timing":100,"total_sleep":65}},
"nutrition":{"calories_logged":0,"calories_target":1752.9,"protein_logged":0,"protein_target":150,"water_logged":0,"water_target":125},
"training":{"sessions_7d":1,"last_workout":{"date":"2026-12-06","title":"Full Body 1"}},
"weight":{"latest":186.3,"prior":round(kg[dt.date(2026,11,28)],1),"unit":"lb"},
"trend":{"trend_weight":round(t,1),"weekly_rate_lb":round(rate,2),"goal_weight":155,"goal_date":"2027-06-01","projected_goal_date":proj,"on_pace":on,"note":"EMA trend (alpha 0.1) over 45 days of Withings weigh-ins."},
"streak":{"current_streak":24,"status":"Push","message":"Readiness 81 and six days since your last lift — body's ready, so train today. The rest days this week were the right call and the streak holds at 24."}}
subprocess.run(["python3","build_dashboard.py",json.dumps(d)],check=True)
