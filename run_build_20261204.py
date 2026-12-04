import json,subprocess,re,datetime as dt
src=open("calc_20261203c.py").read()
w=json.loads(re.search(r"^w=(\{.*\})$",src,re.M).group(1))
w["2026-11-08"]=84.833
d=dt.date(2026,10,19);last=None;t=[]
while d<=dt.date(2026,12,4):
    k=d.isoformat()
    if k in w: last=w[k]
    a=last*2.20462
    t.append(a if not t else t[-1]+0.1*(a-t[-1])); d+=dt.timedelta(1)
rate=(t[-1]-t[-15])/14*7
print(t[-1],t[-15],rate)
P=json.load(open("cron_payload_20261203d.json"))
P["date"]="2026-12-04"
P["readiness"]={"score":62,"trend":[80,87,75,81,81,72,80,62],"contributors":{"activity_balance":96,"body_temperature":100,"hrv_balance":81,"previous_day_activity":73,"previous_night":1,"recovery_index":90,"resting_heart_rate":48,"sleep_balance":59,"sleep_regularity":77}}
P["sleep"]={"score":47,"trend":[87,82,77,66,66,78,47][-7:] if False else [78,87,82,77,66,66,78,47],"contributors":{"deep_sleep":69,"efficiency":34,"latency":1,"rem_sleep":67,"restfulness":57,"timing":82,"total_sleep":37}}
P["nutrition"].update(calories_logged=0,protein_logged=0,water_logged=0)
P["training"]={"sessions_7d":0,"last_workout":{"date":"2026-11-26","title":"Full Body Circuit — Calorie Burn (Thanksgiving swap)"}}
P["weight"]={"latest":185.4,"prior":round(83.553*2.20462,1),"unit":"lb"}
P["trend"].update(trend_weight=round(t[-1],1),weekly_rate_lb=round(rate,2),projected_goal_date="not on current pace",on_pace=False,note="EMA trend roughly flat over 14 days; goal needs ~1 lb/wk.")
P["focus"]=f"Readiness 62 after a rough night (sleep 47, efficiency 34) — keep today light or take it as rest. Weight trend {t[-1]:.1f} lb ({rate:+.2f} lb/wk) is still short of the ~1 lb/wk the June goal needs."
P["streak"]={"current_streak":23,"status":"Rest","message":"Readiness 62 after a short, broken night — rest or an easy walk is the right call today, and the streak holds. Pick the lifting back up when sleep recovers."}
json.dump(P,open("cron_payload_20261204.json","w"))
r=subprocess.run(["python3","build_dashboard.py",json.dumps(P)],capture_output=True,text=True)
print(r.returncode,r.stdout[-300:],r.stderr[-300:])
