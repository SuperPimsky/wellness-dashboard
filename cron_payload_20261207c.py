import json,subprocess,datetime as dt
w={"2026-10-23":85.456,"2026-10-24":86.332,"2026-10-25":85.825,"2026-10-27":85.593,"2026-10-28":85.073,"2026-10-30":84.785,"2026-10-31":84.416,"2026-11-01":83.745,"2026-11-02":84.019,"2026-11-03":83.882,"2026-11-04":84.388,"2026-11-05":84.854,"2026-11-06":84.73,"2026-11-07":85.853,"2026-11-08":84.703,"2026-11-09":85.059,"2026-11-10":84.785,"2026-11-11":84.799,"2026-11-12":85.155,"2026-11-13":84.593,"2026-11-14":84.648,"2026-11-16":84.21,"2026-11-17":84.279,"2026-11-18":83.649,"2026-11-19":83.854,"2026-11-20":83.553,"2026-11-22":84.607,"2026-11-23":85.73,"2026-11-24":84.867,"2026-11-26":84.429,"2026-11-28":86.414,"2026-11-30":86.127,"2026-12-01":85.36,"2026-12-02":84.717,"2026-12-03":84.114,"2026-12-04":84.539,"2026-12-06":84.84,"2026-12-07":85.771}
d=dt.date(2026,10,23);last=None;t=[]
while d<=dt.date(2026,12,7):
    k=d.isoformat();last=w.get(k,last)
    a=last*2.20462
    t.append(a if not t else t[-1]+0.1*(a-t[-1])); d+=dt.timedelta(1)
rate=(t[-1]-t[-15])/14*7
print(t[-1],t[-15],rate)
P=json.load(open("cron_payload_20261207b.json"))
rc={"activity_balance":98,"body_temperature":100,"hrv_balance":75,"previous_day_activity":86,"previous_night":53,"recovery_index":39,"resting_heart_rate":59,"sleep_balance":62,"sleep_regularity":77}
sc={"deep_sleep":94,"efficiency":93,"latency":97,"rem_sleep":41,"restfulness":95,"timing":100,"total_sleep":32}
P["readiness"]={"score":69,"trend":[81,81,72,80,77,73,74,69],"contributors":rc}
P["sleep"]={"score":68,"trend":[77,66,66,78,82,87,82,68],"contributors":sc}
P["nutrition"].update(calories_logged=735.78,protein_logged=118.23,water_logged=48.29)
P["weight"]={"latest":189.1,"prior":round(84.113*2.20462,1) if False else round(w["2026-11-23"]*2.20462,1),"unit":"lb"}
P["trend"].update(trend_weight=round(t[-1],1),weekly_rate_lb=round(rate,2),projected_goal_date="not on current pace",on_pace=False)
P["focus"]=f"Short night (sleep 68, total-sleep score 32) and readiness 69 after yesterday's lift: keep today light. The bigger gap is the scale: trend {t[-1]:.1f} lb, {rate:+.2f} lb/wk, vs the ~-1 lb/wk a 155 lb June goal needs. Today's 189.1 is a one-day bump on a flat trend."
P["streak"]={"current_streak":23,"status":"Light","message":"Lifted yesterday and slept short, so an easy day is the right call, and the streak holds."}
json.dump(P,open("cron_payload_20261207c.json","w"))
r=subprocess.run(["python3","build_dashboard.py",json.dumps(P)],capture_output=True,text=True);print(r.stdout[-300:],r.stderr[-300:])
