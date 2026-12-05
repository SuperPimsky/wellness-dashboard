import json,subprocess,datetime as dt
w={}
for k,v in [("2026-12-04",84.539),("2026-12-03",84.114),("2026-12-02",84.717),("2026-12-01",85.36),("2026-11-30",86.127),("2026-11-28",86.414),("2026-11-26",84.429),("2026-11-24",84.867),("2026-11-23",85.73),("2026-11-22",84.607),("2026-11-20",83.553),("2026-11-19",83.854),("2026-11-18",83.649),("2026-11-17",84.279),("2026-11-16",84.21),("2026-11-14",84.648),("2026-11-13",84.593),("2026-11-12",85.155),("2026-11-11",84.799),("2026-11-10",84.785),("2026-11-09",85.059),("2026-11-08",84.703),("2026-11-07",85.853),("2026-11-06",84.73),("2026-11-05",84.854),("2026-11-04",84.388),("2026-11-03",83.882),("2026-11-02",84.019),("2026-11-01",83.745),("2026-10-31",84.416),("2026-10-30",84.785),("2026-10-28",85.073),("2026-10-27",85.593),("2026-10-25",85.825),("2026-10-24",86.332),("2026-10-23",85.456),("2026-10-22",86.031),("2026-10-21",86.14),("2026-10-20",86.387)]: w[k]=v
d=dt.date(2026,10,20);last=None;t=[]
while d<=dt.date(2026,12,4):
    k=d.isoformat()
    if k in w:last=w[k]
    a=last*2.20462
    t.append(a if not t else t[-1]+0.1*(a-t[-1]));d+=dt.timedelta(1)
rate=(t[-1]-t[-15])/14*7
print(t[-1],t[-15],rate)
P=json.load(open("cron_payload_20261204b.json"))
rc=lambda L:[x for x in L]
P["readiness"]={"score":77,"trend":[80,87,75,81,81,72,80,77],"contributors":{"activity_balance":96,"body_temperature":99,"hrv_balance":81,"previous_day_activity":73,"previous_night":89,"recovery_index":86,"resting_heart_rate":56,"sleep_balance":67,"sleep_regularity":77}}
P["sleep"]={"score":82,"trend":[78,87,82,77,66,66,78,82],"contributors":{"deep_sleep":97,"efficiency":96,"latency":83,"rem_sleep":74,"restfulness":94,"timing":100,"total_sleep":66}}
P["nutrition"]={"calories_logged":2136.13,"calories_target":1752.91,"protein_logged":174.87,"protein_target":150,"water_logged":34.41,"water_target":125}
P["training"]={"sessions_7d":0,"last_workout":{"date":"2026-11-26","title":"Full Body Circuit — Calorie Burn (Thanksgiving swap)"}}
P["weight"]={"latest":186.4,"prior":round(83.553*2.20462,1),"unit":"lb"}
P["trend"].update(trend_weight=round(t[-1],1),weekly_rate_lb=round(rate,2),projected_goal_date="not on current pace",on_pace=False,note="EMA trend roughly flat over 14 days; goal needs ~1 lb/wk.")
P["focus"]=f"8 days since your last lift (11/26) and readiness is 77 with sleep 82 — body's ready, get a session in today or tomorrow. Weight trend {t[-1]:.1f} lb ({rate:+.2f} lb/wk) is still short of the ~1 lb/wk the June goal needs."
P["streak"]={"current_streak":23,"status":"Push","message":"Sleep bounced back to 82 and readiness is 77 — your body's ready for a real session; the streak is intact, so just pick it back up."}
json.dump(P,open("cron_payload_20261204c.json","w"))
r=subprocess.run(["python3","build_dashboard.py",json.dumps(P)],capture_output=True,text=True)
print(r.returncode,r.stdout[-300:],r.stderr[-300:])
