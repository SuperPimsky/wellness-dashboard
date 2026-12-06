import json,subprocess,datetime as dt
m="""12-04 84.539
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
11-08 84.703
11-07 85.853
11-06 84.73
11-05 84.854
11-04 84.388
11-03 83.882
11-02 84.019
11-01 83.745
10-31 84.416
10-30 84.785
10-28 85.073
10-27 85.593
10-25 85.825
10-24 86.332
10-23 85.456
10-22 86.031"""
w={}
for l in m.splitlines():
    d,v=l.split();w[dt.date(2026,int(d[:2]),int(d[3:]))]=float(v)*2.20462
day=dt.date(2026,10,22);end=dt.date(2026,12,6);last=None;t=[];
while day<=end:
    last=w.get(day,last);t.append(last) if not t else t.append(t[-1]+0.1*(last-t[-1]));day+=dt.timedelta(1)
tw=t[-1];rate=(t[-1]-t[-15])/14*7
print(tw,rate)
rd=[75,81,81,72,80,77,73,74]; sl=[82,77,66,66,78,82,87,82]
rc=json.loads('{"activity_balance":88,"body_temperature":86,"hrv_balance":76,"previous_day_activity":42,"previous_night":88,"recovery_index":73,"resting_heart_rate":75,"sleep_balance":70,"sleep_regularity":77}')
sc={"deep_sleep":96,"efficiency":93,"latency":75,"rem_sleep":78,"restfulness":68,"timing":63,"total_sleep":89}
p={"date":"2026-12-06","focus":f"10 days since your last Hevy session (11/26) with readiness 72-81 all week, so recovery isn't the limiter. Readiness 74 and sleep 82 today: get a moderate session in. Trend weight {tw:.1f} lb ({rate:+.2f} lb/wk) is flat against the 155 goal.",
"readiness":{"score":74,"trend":rd,"contributors":rc},"sleep":{"score":82,"trend":sl,"contributors":sc},
"nutrition":{"calories_logged":42.08,"calories_target":1752.91,"protein_logged":7.77,"protein_target":150,"water_logged":7.62,"water_target":125},
"training":{"sessions_7d":0,"last_workout":{"date":"2026-11-26","title":"Full Body Circuit — Calorie Burn (Thanksgiving swap, Thu 11/26)"}},
"weight":{"latest":186.4,"prior":round(w[dt.date(2026,11,22)],1),"unit":"lb"},
"trend":{"trend_weight":round(tw,1),"weekly_rate_lb":round(rate,2),"goal_weight":155,"goal_date":"2027-06-01","projected_goal_date":"not on current pace","on_pace":False,"note":"EMA trend (Happy Scale-style, 0.1 smoothing) over 45 days of Withings weigh-ins."},
"streak":{"current_streak":23,"status":"Moderate","message":"Readiness is solid and it's been a few days off, so a moderate session fits today. Gaps happen; the streak holds, pick it back up when you're ready."}}
json.dump(p,open('cron_payload_20261206c.json','w'))
print(subprocess.run(['python3','build_dashboard.py',json.dumps(p)],capture_output=True,text=True))
