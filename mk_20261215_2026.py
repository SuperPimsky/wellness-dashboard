import json,subprocess,datetime as dt
raw={"2026-12-15":84.58,"2026-12-14":84.799,"2026-12-12":84.785,"2026-12-11":84.484,"2026-12-10":84.416,"2026-12-08":86.044,"2026-12-07":85.771,"2026-12-06":84.84,"2026-12-04":84.539,"2026-12-03":84.114,"2026-12-02":84.717,"2026-12-01":85.36,"2026-11-30":86.127,"2026-11-28":86.414,"2026-11-26":84.429,"2026-11-24":84.867,"2026-11-23":85.73,"2026-11-22":84.607,"2026-11-20":83.553,"2026-11-19":83.854,"2026-11-18":83.649,"2026-11-17":84.279,"2026-11-16":84.21,"2026-11-14":84.648,"2026-11-13":84.593,"2026-11-12":85.155,"2026-11-11":84.799,"2026-11-10":84.785,"2026-11-09":85.059,"2026-11-08":84.963,"2026-11-07":85.853,"2026-11-06":84.73,"2026-11-05":84.854,"2026-11-04":84.388,"2026-11-03":83.882,"2026-11-02":84.019,"2026-11-01":83.745,"2026-10-31":84.416,"2026-10-30":84.785}
d=dt.date(2026,10,30);end=dt.date(2026,12,15);act=[];last=None
while d<=end:
    k=d.isoformat()
    if k in raw:last=raw[k]*2.20462
    act.append(last);d+=dt.timedelta(1)
t=[act[0]]
for a in act[1:]:t.append(t[-1]+0.1*(a-t[-1]))
tw=t[-1];rate=(t[-1]-t[-15])/14*7
print(tw,rate)
if rate<-0.1:
    days=(tw-155)/(-rate)*7;proj=(end+dt.timedelta(days)).isoformat();on=proj<="2027-06-01"
else: proj="not on current pace";on=False
r=[69,77,81,88,81,81,82,82]; s=[68,73,73,75,80,90,73,80]
rc={"activity_balance":95,"body_temperature":100,"hrv_balance":78,"previous_day_activity":77,"previous_night":85,"recovery_index":56,"resting_heart_rate":93,"sleep_balance":70,"sleep_regularity":82}
sc={"deep_sleep":94,"efficiency":95,"latency":81,"rem_sleep":93,"restfulness":75,"timing":100,"total_sleep":65}
p={"date":"2026-12-15","focus":f"Readiness 82, sleep 80: recovered and two days out from Full Body 2 (12/13), so a moderate session fits. But the scale trend is flat at {tw:.1f} lb ({rate:+.2f} lb/wk), so 155 lb by June needs an actual deficit. At 8:26pm you're at 515 of 1,753 kcal and 52 of 150 g protein: either meals are unlogged or protein is badly short.",
"readiness":{"score":82,"trend":r,"contributors":rc},"sleep":{"score":80,"trend":s,"contributors":sc},
"nutrition":{"calories_logged":514.8,"calories_target":1752.91,"protein_logged":52.4,"protein_target":150,"water_logged":23.4,"water_target":125},
"training":{"sessions_7d":1,"last_workout":{"date":"2026-12-13","title":"Full Body 2"}},
"weight":{"latest":186.5,"prior":round(raw["2026-12-01"]*2.20462,1),"unit":"lb"},
"trend":{"trend_weight":round(tw,1),"weekly_rate_lb":round(rate,2),"goal_weight":155,"goal_date":"2027-06-01","projected_goal_date":proj,"on_pace":on,"note":"EMA trend (Happy Scale-style, 0.1 smoothing) from Withings daily weigh-ins."},
"streak":{"current_streak":26,"status":"Moderate","message":"Two days since Full Body 2 (12/13) and recovery looks solid. A moderate session fits, and yesterday's rest was the right call."}}
json.dump(p,open("payload_20261215_2026.json","w"))
print(subprocess.run(["python3","build_dashboard.py",json.dumps(p)],capture_output=True,text=True))
