import json,subprocess,datetime as dt,re
src=open("run_build_20261205b.py").read()
raw=re.search(r'raw="""(.*?)"""',src,re.S).group(1)
w={l.split()[0]:float(l.split()[1])*2.20462 for l in raw.splitlines()}
d=dt.date(2026,10,20);end=dt.date(2026,12,5);last=None;t=[];vals=[]
while d<=end:
    k=d.isoformat()
    if k in w:last=w[k]
    vals.append(last);d+=dt.timedelta(1)
for i,v in enumerate(vals):t.append(v if i==0 else t[-1]+0.1*(v-t[-1]))
tw=t[-1];rate=(t[-1]-t[-15])/14*7
print(tw,rate)
if rate<-0.15:
    days=(tw-155)/(-rate/7);proj=(end+dt.timedelta(days)).isoformat();on=proj<="2027-06-01"
else: proj="not on current pace";on=False
rd=[87,75,81,81,72,80,77,73];sl=[87,82,77,66,66,78,82,87]
focus=f"Recovery is fine today (readiness 73, sleep 87), so the issue is the gap: no Hevy session since 11/26 (9 days) while trend weight sits at {tw:.1f} lb, flat-to-up ({rate:+.2f} lb/wk) against the 155 goal. Get a moderate session in today."
p={"date":"2026-12-05","focus":focus,
"readiness":{"score":73,"trend":rd,"contributors":{"activity_balance":99,"body_temperature":92,"hrv_balance":67,"previous_day_activity":76,"previous_night":100,"recovery_index":60,"resting_heart_rate":41,"sleep_balance":73,"sleep_regularity":77}},
"sleep":{"score":87,"trend":sl,"contributors":{"deep_sleep":75,"efficiency":93,"latency":70,"rem_sleep":88,"restfulness":80,"timing":93,"total_sleep":95}},
"nutrition":{"calories_logged":0,"calories_target":1752.91,"protein_logged":0,"protein_target":150,"water_logged":0,"water_target":125},
"training":{"sessions_7d":0,"last_workout":{"date":"2026-11-26","title":"Full Body Circuit — Calorie Burn (Thanksgiving swap, Thu 11/26)"}},
"weight":{"latest":186.4,"prior":round(w["2026-11-20"],1),"unit":"lb"},
"trend":{"trend_weight":round(tw,1),"weekly_rate_lb":round(rate,2),"goal_weight":155,"goal_date":"2027-06-01","projected_goal_date":proj,"on_pace":on,"note":"EMA trend (Happy Scale-style, 0.1 smoothing) over 45 days of Withings weigh-ins."},
"streak":{"current_streak":23,"status":"Moderate","message":"Sleep rebounded to 87 and readiness is a solid 73, so today suits a moderate session. The streak holds; the earlier rest days were the right call, and now the body's ready to pick it back up."}}
json.dump(p,open("cron_payload_20261205c.json","w"))
r=subprocess.run(["python3","build_dashboard.py",json.dumps(p)],capture_output=True,text=True);print(r.stdout[-300:],r.stderr[-300:])
