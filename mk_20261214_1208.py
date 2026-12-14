import json,subprocess,datetime as dt
raw="""12-14 84.799
12-12 84.785
12-11 84.484
12-10 84.416
12-08 86.044
12-07 85.771
12-06 84.84
12-04 84.539
12-03 84.114
12-02 84.717
12-01 85.36
11-30 86.127
11-28 86.414
11-26 84.429
11-24 84.867
11-23 85.73
11-22 84.607
11-20 83.553
11-19 83.854
11-18 83.649
11-17 84.279
11-16 84.21
11-14 84.648
11-13 84.593
11-12 85.155
11-11 84.799
11-10 84.785
11-09 85.059
11-08 84.963
11-07 85.853
11-06 84.73
11-05 84.854
11-04 84.388
11-03 83.882
11-02 84.019
11-01 83.745
10-31 84.416
10-30 84.785"""
w={}
for l in raw.split("\n"):
    d,v=l.split(); w[dt.date(2026,int(d[:2]),int(d[3:]))]=float(v)*2.20462
d=dt.date(2026,10,30);end=dt.date(2026,12,14);last=None;tr=[]
while d<=end:
    last=w.get(d,last)
    tr.append(last if not tr else tr[-1]+0.1*(last-tr[-1]));d+=dt.timedelta(1)
t=tr[-1];t14=tr[-15];rate=(t-t14)/14*7
print(t,t14,rate)
proj="not on current pace";on=False
if rate<-0.1:
    wk=(t-155)/-rate;p=end+dt.timedelta(weeks=wk);proj=p.isoformat();on=p<=dt.date(2027,6,1)
note=f"EMA trend {t:.1f} lb; {rate:+.2f} lb/wk over 14d. Raw scale 186.9 lb on 12/14; Nov 30–Dec 8 bump was water/noise, trend roughly flat."
rd=[69,77,81,88,81,81,82,82];sl=[68,73,73,75,80,90,73,80]
R={"activity_balance":95,"body_temperature":100,"hrv_balance":78,"previous_day_activity":77,"previous_night":85,"recovery_index":56,"resting_heart_rate":93,"sleep_balance":70,"sleep_regularity":82}
S={"deep_sleep":94,"efficiency":95,"latency":81,"rem_sleep":93,"restfulness":75,"timing":100,"total_sleep":65}
P={"date":"2026-12-14",
"focus":f"Readiness 82, sleep 80 — recovered after yesterday's Full Body 2. Weight trend is flat at {t:.1f} lb ({rate:+.2f} lb/wk), so the 155 lb goal needs a real deficit, not just maintenance; hit the 1,753 kcal / 150 g protein target today.",
"readiness":{"score":82,"trend":rd,"contributors":R},
"sleep":{"score":80,"trend":sl,"contributors":S},
"nutrition":{"calories_logged":0,"calories_target":1752.9,"protein_logged":0,"protein_target":150,"water_logged":0,"water_target":125},
"training":{"sessions_7d":1,"last_workout":{"date":"2026-12-13","title":"Full Body 2"}},
"weight":{"latest":186.9,"prior":round(w[dt.date(2026,11,30)],1),"unit":"lb"},
"trend":{"trend_weight":round(t,1),"weekly_rate_lb":round(rate,2),"goal_weight":155,"goal_date":"2027-06-01","projected_goal_date":proj,"on_pace":on,"note":note},
"streak":{"current_streak":25,"status":"Light","message":"Trained yesterday and readiness is solid at 82 — an easy day or a walk keeps the streak alive, and resting today is a fine call too."}}
json.dump(P,open("payload_20261214_1208.json","w"))
r=subprocess.run(["python3","build_dashboard.py",json.dumps(P)],capture_output=True,text=True)
print(r.returncode,r.stdout[-200:],r.stderr[-300:])
