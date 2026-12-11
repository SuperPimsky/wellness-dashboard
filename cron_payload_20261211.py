import json,subprocess,datetime as dt
raw="""12-11 84.484|12-10 84.416|12-08 86.044|12-07 85.771|12-06 84.84|12-04 84.539|12-03 84.114|12-02 84.717|12-01 85.36|11-30 86.127|11-28 86.414|11-26 84.429|11-24 84.867|11-23 85.73|11-22 84.607|11-20 83.553|11-19 83.854|11-18 83.649|11-17 84.279|11-16 84.21|11-14 84.648|11-13 84.593|11-12 85.155|11-11 84.799|11-10 84.785|11-09 85.059|11-08 84.703|11-07 85.853|11-06 84.73|11-05 84.854|11-04 84.388|11-03 83.882|11-02 84.019|11-01 83.745|10-31 84.416|10-30 84.785|10-28 85.073|10-27 85.593"""
w={}
for p in raw.split("|"):
    d,v=p.split();w[dt.date(2026,int(d[:2]),int(d[3:]))]=float(v)*2.20462
d0=dt.date(2026,10,27);end=dt.date(2026,12,11)
t=[];last=None;days=[]
d=d0
while d<=end:
    last=w.get(d,last)
    t.append(last if not t else t[-1]+0.1*(last-t[-1])); days.append(d); d+=dt.timedelta(1)
tw=t[-1];rate=(t[-1]-t[-15])/14*7
print(tw,rate,w[end])
trend_note="EMA trend (alpha 0.1) over 45 days of Withings weigh-ins; day-to-day swings are water noise."
proj="not on current pace";on=False
if rate<-0.1:
    from math import ceil
    pd=end+dt.timedelta(days=(tw-155)/(-rate)*7);proj=pd.isoformat();on=pd<=dt.date(2027,6,1)
rd=[77,73,74,69,77,81,88,81]; sl=[82,87,82,68,73,73,75,80]
rc={"activity_balance":99,"body_temperature":97,"hrv_balance":76,"previous_day_activity":73,"previous_night":85,"recovery_index":72,"resting_heart_rate":92,"sleep_balance":67,"sleep_regularity":80}
sc={"deep_sleep":95,"efficiency":90,"latency":89,"rem_sleep":71,"restfulness":86,"timing":100,"total_sleep":65}
focus=f"Readiness 81, sleep 80, five days since the 12/6 lift: you're recovered, so train today. Trend weight {tw:.1f} lb is moving {rate:+.2f} lb/wk, not on pace for 155 by June; closing that gap is a nutrition job."
p={"date":"2026-12-11","focus":focus,"readiness":{"score":81,"trend":rd,"contributors":rc},"sleep":{"score":80,"trend":sl,"contributors":sc},
"nutrition":{"calories_logged":0,"calories_target":1752.9,"protein_logged":0,"protein_target":150,"water_logged":0,"water_target":125},
"training":{"sessions_7d":1,"last_workout":{"date":"2026-12-06","title":"Full Body 1"}},
"weight":{"latest":round(w[end],1),"prior":round(w[end-dt.timedelta(14)] if end-dt.timedelta(14) in w else 0,1),"unit":"lb"},
"trend":{"trend_weight":round(tw,1),"weekly_rate_lb":round(rate,2),"goal_weight":155,"goal_date":"2027-06-01","projected_goal_date":proj,"on_pace":on,"note":trend_note},
"streak":{"current_streak":24,"status":"Push","message":"Readiness 81 and five days since your last lift: your body's ready, so go use it. The lighter days earlier this week were the right call."}}
if p["weight"]["prior"]==0: p["weight"]["prior"]=round(w[dt.date(2026,11,26)],1)
json.dump(p,open("cron_payload_20261211.json","w"))
print(subprocess.run(["python3","build_dashboard.py",json.dumps(p)],capture_output=True,text=True))
