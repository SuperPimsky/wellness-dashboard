import json,subprocess,datetime as dt
raw={"2026-10-30":84.785,"2026-10-31":84.416,"2026-11-01":83.745,"2026-11-02":84.019,"2026-11-03":83.882,"2026-11-04":84.388,"2026-11-05":84.854,"2026-11-06":84.73,"2026-11-07":85.853,"2026-11-08":84.833,"2026-11-09":85.059,"2026-11-10":84.785,"2026-11-11":84.799,"2026-11-12":85.155,"2026-11-13":84.593,"2026-11-14":84.648,"2026-11-16":84.21,"2026-11-17":84.279,"2026-11-18":83.649,"2026-11-19":83.854,"2026-11-20":83.553,"2026-11-22":84.607,"2026-11-23":85.73,"2026-11-24":84.867,"2026-11-26":84.429,"2026-11-28":86.414,"2026-11-30":86.127,"2026-12-01":85.36,"2026-12-02":84.717,"2026-12-03":84.114,"2026-12-04":84.539,"2026-12-06":84.84,"2026-12-07":85.771,"2026-12-08":86.044,"2026-12-10":84.416,"2026-12-11":84.484,"2026-12-12":84.785}
d=dt.date(2026,10,30);last=None;t=[];days=[]
while d<=dt.date(2026,12,13):
    k=d.isoformat()
    if k in raw:last=raw[k]*2.20462
    if last is not None:
        t.append(last if not t else t[-1]+0.1*(last-t[-1]));days.append(k)
    d+=dt.timedelta(1)
tw=t[-1];rate=(t[-1]-t[-15])/14*7
print(tw,rate)
rt=[74,69,77,81,88,81,81,82]; st=[82,68,73,73,75,80,90,73]
rc={"activity_balance":89,"body_temperature":100,"hrv_balance":81,"previous_day_activity":44,"previous_night":67,"recovery_index":100,"resting_heart_rate":67,"sleep_balance":68,"sleep_regularity":82}
sc={"deep_sleep":96,"efficiency":74,"latency":4,"rem_sleep":73,"restfulness":74,"timing":99,"total_sleep":77}
flat=rate>-0.25
p={"date":"2026-12-13","focus":f"Trend weight is stuck at {tw:.1f} lb ({rate:+.2f} lb/wk) against a 155 lb goal for June 1 — the scale isn't moving, so the lever is intake, not training. Readiness 82, Full Body 2 done. Tonight: 1,125 of 1,753 kcal and 107 of 150 g protein logged, water only 29 of 125 oz.",
"readiness":{"score":82,"trend":rt,"contributors":rc},"sleep":{"score":73,"trend":st,"contributors":sc},
"nutrition":{"calories_logged":1125.07,"calories_target":1752.91,"protein_logged":107.09,"protein_target":150,"water_logged":28.85,"water_target":125},
"training":{"sessions_7d":1,"last_workout":{"date":"2026-12-13","title":"Full Body 2"}},
"weight":{"latest":186.9,"prior":round(raw["2026-11-28"]*2.20462,1),"unit":"lb"},
"trend":{"trend_weight":round(tw,1),"weekly_rate_lb":round(rate,2),"goal_weight":155,"goal_date":"2027-06-01","projected_goal_date":"not on current pace","on_pace":False,"note":"EMA trend (Happy Scale-style, alpha 0.1) over 45 days; flat to slightly down."},
"streak":{"current_streak":24,"status":"Light","message":"Full Body 2 is in the books on 82 readiness — good work; easy evening, let it recover."}}
if not flat: print("NOT FLAT")
json.dump(p,open("payload_20261213_2000.json","w"))
print(subprocess.run(["python3","build_dashboard.py",json.dumps(p)],capture_output=True,text=True))
