import json,subprocess,re
P=json.load(open("cron_payload_20261206.json"))
src=open("cron_payload_20261206.py").read()
m=eval(re.search(r'm=(\{.*?\})\n',src).group(1))
import datetime as dt
d=dt.date(2026,10,22);end=dt.date(2026,12,6);last=None;t=None;ts=[]
while d<=end:
    k=d.isoformat()
    if k in m:last=m[k]*2.20462
    t=last if t is None else t+0.1*(last-t)
    ts.append(t);d+=dt.timedelta(1)
tt=ts[-1];rate=(tt-ts[-15])/14*7
P["readiness"]={"score":45,"trend":[75,81,81,72,80,77,73,45],"contributors":{"activity_balance":88,"body_temperature":100,"hrv_balance":72,"previous_day_activity":41,"previous_night":1,"recovery_index":28,"resting_heart_rate":17,"sleep_balance":55,"sleep_regularity":77}}
P["sleep"]={"score":43,"trend":[82,77,66,66,78,82,87,43],"contributors":{"deep_sleep":85,"efficiency":53,"latency":1,"rem_sleep":23,"restfulness":49,"timing":96,"total_sleep":29}}
P["trend"].update(trend_weight=round(tt,1),weekly_rate_lb=round(rate,2))
P["focus"]=f"Readiness 45 and sleep 43 (resting HR contributor 17, total sleep 29): rest or easy walk only today, no hard session. Trend weight {tt:.1f} lb ({rate:+.2f} lb/wk) is flat vs the 155 goal, and the last Hevy session was 11/26; resume with a moderate one once sleep recovers."
P["streak"]={"current_streak":23,"status":"Rest","message":"Readiness 45 after a rough night: rest is the right call today, and the streak holds. Pick training back up when sleep recovers."}
json.dump(P,open("cron_payload_20261206b.json","w"))
r=subprocess.run(["python3","build_dashboard.py",json.dumps(P)],capture_output=True,text=True);print(tt,rate,r.stdout[-200:],r.stderr[-200:])
