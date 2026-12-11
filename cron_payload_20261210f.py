import json,subprocess,datetime as dt
raw="""2026-10-27 85.593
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
2026-12-04 84.539
2026-12-06 84.84
2026-12-07 85.771
2026-12-08 86.044
2026-12-10 84.416"""
w={l.split()[0]:float(l.split()[1])*2.20462 for l in raw.splitlines()}
d=dt.date(2026,10,27);end=dt.date(2026,12,10);t=None;last=None;ser=[]
while d<=end:
    k=d.isoformat()
    if k in w:last=w[k]
    t=last if t is None else t+0.1*(last-t)
    ser.append(t);d+=dt.timedelta(1)
tt=ser[-1];rate=(ser[-1]-ser[-15])/14*7
print(tt,rate,w['2026-12-10'],w['2026-11-26'])
if rate<-0.15:
    wk=(tt-155)/-rate;proj=(end+dt.timedelta(weeks=wk)).isoformat();on=proj<="2027-06-01"
else: proj="not on current pace";on=False
rs=[80,77,73,74,69,77,81,88];ss=[78,82,87,82,68,73,73,75]
rc={"activity_balance":96,"body_temperature":93,"hrv_balance":76,"previous_day_activity":76,"previous_night":72,"recovery_index":100,"resting_heart_rate":100,"sleep_balance":67,"sleep_regularity":79}
sc={"deep_sleep":95,"efficiency":83,"latency":86,"rem_sleep":89,"restfulness":58,"timing":95,"total_sleep":60}
p={"date":"2026-12-10","focus":f"Readiness 88 is your best of the week, so training today is fine. The real drag is weight: trend {tt:.1f} lb, {rate:+.1f} lb/wk, so you're not on pace for 155 by June. Calories and protein landed (1859 kcal, 171 g); water only 73 of 125 oz.",
"readiness":{"score":88,"trend":rs,"contributors":rc},"sleep":{"score":75,"trend":ss,"contributors":sc},
"nutrition":{"calories_logged":1858.7,"calories_target":1752.9,"protein_logged":171.0,"protein_target":150,"water_logged":73.4,"water_target":125},
"training":{"sessions_7d":1,"last_workout":{"date":"2026-12-06","title":"Full Body 1"}},
"weight":{"latest":round(w['2026-12-10'],1),"prior":round(w['2026-11-26'],1),"unit":"lb"},
"trend":{"trend_weight":round(tt,1),"weekly_rate_lb":round(rate,2),"goal_weight":155,"goal_date":"2027-06-01","projected_goal_date":proj,"on_pace":on,"note":"EMA trend (alpha 0.1) over 45 days of Withings weigh-ins; day-to-day swings are water noise."},
"streak":{"current_streak":24,"status":"Push","message":"Readiness 88 and four days since your last lift: your body's ready, so go use it. The lighter days earlier this week were the right call."}}
print(p["focus"])
print(subprocess.run(["python3","build_dashboard.py",json.dumps(p)],capture_output=True,text=True))
