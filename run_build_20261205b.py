import json,subprocess,datetime as dt
raw="""2026-10-20 86.387
2026-10-21 86.14
2026-10-22 86.031
2026-10-23 85.456
2026-10-24 86.332
2026-10-25 85.825
2026-10-27 85.593
2026-10-28 85.073
2026-10-30 84.785
2026-10-31 84.416
2026-11-01 83.745
2026-11-02 84.019
2026-11-03 83.882
2026-11-04 84.388
2026-11-05 84.854
2026-11-06 84.73
2026-11-07 85.853
2026-11-08 84.833
2026-11-09 85.059
2026-11-10 84.785
2026-11-11 84.799
2026-11-12 85.155
2026-11-13 84.593
2026-11-14 84.648
2026-11-16 84.21
2026-11-17 84.279
2026-11-18 83.649
2026-11-19 83.854
2026-11-20 83.553
2026-11-22 84.607
2026-11-23 85.73
2026-11-24 84.867
2026-11-26 84.429
2026-11-28 86.414
2026-11-30 86.127
2026-12-01 85.36
2026-12-02 84.717
2026-12-03 84.114
2026-12-04 84.539"""
w={l.split()[0]:float(l.split()[1])*2.20462 for l in raw.splitlines()}
d=dt.date(2026,10,20);end=dt.date(2026,12,5);last=None;t=[];vals=[]
while d<=end:
    k=d.isoformat()
    if k in w:last=w[k]
    vals.append(last);d+=dt.timedelta(1)
for i,v in enumerate(vals):t.append(v if i==0 else t[-1]+0.1*(v-t[-1]))
tw=t[-1];rate=(t[-1]-t[-15])/14*7
print(tw,rate)
if rate<-0.15:
    days=(tw-155)/(-rate/7);proj=(end+dt.timedelta(days)).isoformat();on=proj<="2027-06-01"
else: proj="not on current pace";on=False
rd=[87,75,81,81,72,80,77,58];sl=[87,82,77,66,66,78,82,64]
p={"date":"2026-12-05",
"focus":"Readiness 58 today, resting HR contributor at 1 and sleep 64 (47 total-sleep). Take today easy or off; no hard session. Also 9 days since last Hevy session (11/26): a light one on a better-recovered day beats forcing it now.",
"readiness":{"score":58,"trend":rd,"contributors":{"activity_balance":99,"body_temperature":92,"hrv_balance":58,"previous_day_activity":76,"previous_night":44,"recovery_index":82,"resting_heart_rate":1,"sleep_balance":61,"sleep_regularity":77}},
"sleep":{"score":64,"trend":sl,"contributors":{"deep_sleep":54,"efficiency":86,"latency":72,"rem_sleep":72,"restfulness":71,"timing":86,"total_sleep":47}},
"nutrition":{"calories_logged":0,"calories_target":1752.91,"protein_logged":0,"protein_target":150,"water_logged":0,"water_target":125},
"training":{"sessions_7d":0,"last_workout":{"date":"2026-11-26","title":"Full Body Circuit — Calorie Burn (Thanksgiving swap, Thu 11/26)"}},
"weight":{"latest":round(84.539*2.20462,1),"prior":round(w["2026-11-20"],1),"unit":"lb"},
"trend":{"trend_weight":round(tw,1),"weekly_rate_lb":round(rate,2),"goal_weight":155,"goal_date":"2027-06-01","projected_goal_date":proj,"on_pace":on,"note":"EMA trend (Happy Scale-style, 0.1 smoothing) over 45 days of Withings weigh-ins."},
"streak":{"current_streak":23,"status":"Rest","message":"Readiness dipped to 58 after a short night, so a rest day is the right call today. The streak holds, and you'll pick training back up when the body says go."}}
print(json.dumps(p["trend"]))
json.dump(p,open("cron_payload_20261205b.json","w"))
print(subprocess.run(["python3","build_dashboard.py",json.dumps(p)],capture_output=True,text=True))
