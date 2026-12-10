import json,subprocess,datetime
raw="""2026-10-26 85.593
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
2026-11-08 84.703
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
2026-12-08 86.044"""
d={l.split()[0]:float(l.split()[1])*2.20462 for l in raw.splitlines()}
s=datetime.date(2026,10,26);e=datetime.date(2026,12,10)
days=[];last=None;x=s
while x<=e:
    k=x.isoformat();last=d.get(k,last);days.append(last);x+=datetime.timedelta(1)
t=[days[0]]
for a in days[1:]:t.append(t[-1]+0.1*(a-t[-1]))
tw=t[-1];rate=(t[-1]-t[-15])/14*7
print(tw,t[-15],rate)
if rate<-0.1:
    wks=(tw-155)/-rate;proj=(e+datetime.timedelta(weeks=wks)).isoformat();on=proj<="2027-06-01"
else: proj="not on current pace";on=False
p={"date":"2026-12-10",
"focus":f"Readiness 81, HRV balance and sleep are fine. The problem is weight: trend {tw:.1f} lb, up {rate:+.1f} lb/wk over 14 days against a 1 lb/wk loss target. Post-Thanksgiving drift is real, so tighten intake now. Last lift was 12/06.",
"readiness":{"score":81,"trend":[80,77,73,74,69,77,81][-7:]+[],"contributors":{"activity_balance":94,"body_temperature":100,"hrv_balance":73,"previous_day_activity":75,"previous_night":67,"recovery_index":52,"resting_heart_rate":83,"sleep_balance":66,"sleep_regularity":77}},
"sleep":{"score":73,"trend":[78,82,87,82,68,73,73],"contributors":{"deep_sleep":96,"efficiency":88,"latency":59,"rem_sleep":61,"restfulness":67,"timing":100,"total_sleep":63}},
"nutrition":{"calories_logged":0,"calories_target":1752.91,"protein_logged":0,"protein_target":150,"water_logged":0,"water_target":125},
"training":{"sessions_7d":1,"last_workout":{"date":"2026-12-06","title":"Full Body 1"}},
"weight":{"latest":round(86.044*2.20462,1),"prior":round(84.867*2.20462,1),"unit":"lb"},
"trend":{"trend_weight":round(tw,1),"weekly_rate_lb":round(rate,2),"goal_weight":155,"goal_date":"2027-06-01","projected_goal_date":proj,"note":"EMA trend (0.1) over 45 days; raw scale swings of 2 lb are water/food noise.","on_pace":on},
"streak":{"current_streak":24,"status":"Push","message":"Readiness is 81 and it's been four days since you lifted, so today is a good day to train. The rest days were the right call, and the streak is intact."}}
p["readiness"]["trend"]=[80,80,77,73,74,69,77,81][:8]
p["sleep"]["trend"]=[78,78,82,87,82,68,73,73]
json.dump(p,open("cron_payload_20261210.json","w"))
print(subprocess.run(["python3","build_dashboard.py",json.dumps(p)],capture_output=True,text=True))
