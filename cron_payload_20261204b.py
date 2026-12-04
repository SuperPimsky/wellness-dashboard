import json,subprocess,datetime as dt
raw="""12-04 84.539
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
10-22 86.031
10-21 86.14
10-20 86.387"""
d={}
for l in raw.split("\n"):
    a,b=l.split();d[dt.date(2026,int(a[:2]),int(a[3:]))]=float(b)*2.20462
days=sorted(d);cur=days[0];last=None;vals=[]
while cur<=dt.date(2026,12,4):
    last=d.get(cur,last);vals.append(last);cur+=dt.timedelta(1)
t=[vals[0]]
for v in vals[1:]:t.append(t[-1]+0.1*(v-t[-1]))
tw=t[-1];rate=(t[-1]-t[-15])/14*7
if rate<-0.2:
    wks=(tw-155)/-rate;proj=(dt.date(2026,12,4)+dt.timedelta(weeks=wks)).isoformat();on=proj<="2027-06-01"
else: proj="not on current pace";on=False
rt=[80,87,75,81,81,72,80,77];st=[78,87,82,77,66,66,78,82]
rc={"activity_balance":96,"body_temperature":99,"hrv_balance":81,"previous_day_activity":73,"previous_night":89,"recovery_index":86,"resting_heart_rate":56,"sleep_balance":67,"sleep_regularity":77}
sc={"deep_sleep":97,"efficiency":96,"latency":83,"rem_sleep":74,"restfulness":94,"timing":100,"total_sleep":66}
p={"date":"2026-12-04",
"focus":f"Trend weight {tw:.1f} lb, {rate:+.2f} lb/wk: flat, not on pace for 155 by June 1. No lifting since 11/26 (8 days) while readiness is 77 with RHR contributor strong, so today is a green light for a session. Calories 971 of 1,753 and protein 122 of 150 at midday, on track.",
"readiness":{"score":77,"trend":rt,"contributors":rc},"sleep":{"score":82,"trend":st,"contributors":sc},
"nutrition":{"calories_logged":971.5,"calories_target":1752.9,"protein_logged":121.6,"protein_target":150,"water_logged":26.8,"water_target":125},
"training":{"sessions_7d":0,"last_workout":{"date":"2026-11-26","title":"Full Body Circuit — Calorie Burn (Thanksgiving swap)"}},
"weight":{"latest":186.4,"prior":round(d[dt.date(2026,11,20)],1),"unit":"lb"},
"trend":{"trend_weight":round(tw,1),"weekly_rate_lb":round(rate,2),"goal_weight":155,"goal_date":"2027-06-01","projected_goal_date":proj,"on_pace":on,"note":"Smoothed EMA trend; day-to-day scale swings are water/food noise."},
"streak":{"current_streak":10,"status":"Push","message":"Readiness is solid and it's been a few days since you trained, so your body's ready for a real session today. The quiet stretch since Thanksgiving was a fair recovery call, and the streak holds."}}
print(json.dumps(p)[:0]);print(tw,rate,proj)
subprocess.run(["python3","build_dashboard.py",json.dumps(p)],check=True)
