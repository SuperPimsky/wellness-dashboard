import json,subprocess,datetime as dt
raw="""2026-12-08 86.044
2026-12-07 85.771
2026-12-06 84.84
2026-12-04 84.539
2026-12-03 84.114
2026-12-02 84.717
2026-12-01 85.36
2026-11-30 86.127
2026-11-28 86.414
2026-11-26 84.429
2026-11-24 84.867
2026-11-23 85.73
2026-11-22 84.607
2026-11-20 83.553
2026-11-19 83.854
2026-11-18 83.649
2026-11-17 84.279
2026-11-16 84.21
2026-11-14 84.648
2026-11-13 84.593
2026-11-12 85.155
2026-11-11 84.799
2026-11-10 84.785
2026-11-09 85.059
2026-11-08 84.8325
2026-11-07 85.853
2026-11-06 84.73
2026-11-05 84.854
2026-11-04 84.388
2026-11-03 83.882
2026-11-02 84.019
2026-11-01 83.745
2026-10-31 84.416
2026-10-30 84.785
2026-10-28 85.073
2026-10-27 85.593
2026-10-25 85.825"""
w={l.split()[0]:float(l.split()[1])*2.20462 for l in raw.splitlines()}
d=dt.date(2026,10,25);end=dt.date(2026,12,9);act=[];last=None
while d<=end:
    last=w.get(d.isoformat(),last);act.append(last);d+=dt.timedelta(1)
t=[act[0]]
for a in act[1:]:t.append(t[-1]+0.1*(a-t[-1]))
rate=(t[-1]-t[-15])/14*7
print(t[-1],t[-15],rate)
payload={"date":"2026-12-09",
"focus":f"Trend weight {t[-1]:.1f} lb, {rate:+.2f} lb/wk, against a 155 lb June goal that needs about -1 lb/wk: still the gap to close. Readiness 81, sleep 73, so a real session fits tomorrow. Today: 1954 kcal vs 1753 target (over), protein 182 g (hit), water 60 of 125 oz.",
"readiness":{"score":81,"trend":[72,80,77,73,74,69,77,81],"contributors":{"activity_balance":94,"body_temperature":100,"hrv_balance":73,"previous_day_activity":75,"previous_night":67,"recovery_index":52,"resting_heart_rate":83,"sleep_balance":66,"sleep_regularity":77}},
"sleep":{"score":73,"trend":[66,78,82,87,82,68,73,73],"contributors":{"deep_sleep":96,"efficiency":88,"latency":59,"rem_sleep":61,"restfulness":67,"timing":100,"total_sleep":63}},
"nutrition":{"calories_logged":1953.68,"calories_target":1752.91,"protein_logged":182.14,"protein_target":150,"water_logged":60.04,"water_target":125},
"training":{"sessions_7d":1,"last_workout":{"date":"2026-12-06","title":"Full Body 1"}},
"weight":{"latest":189.7,"prior":round(act[-15],1),"unit":"lb"},
"trend":{"trend_weight":round(t[-1],1),"weekly_rate_lb":round(rate,2),"goal_weight":155,"goal_date":"2027-06-01","projected_goal_date":"not on current pace","on_pace":False,"note":"EMA trend (Happy Scale-style, 0.1 smoothing) over 45 days of Withings weigh-ins."},
"streak":{"current_streak":24,"status":"Push","message":"Readiness is 81 and it's been three days since you lifted, so your body's ready for a real session; the streak holds."}}
if rate<-0.1: raise SystemExit("rate neg, recheck")
print(subprocess.run(["python3","build_dashboard.py",json.dumps(payload)],capture_output=True,text=True))
