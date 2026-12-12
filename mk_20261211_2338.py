import json,subprocess,datetime as dt
raw="""2026-12-11 84.484
2026-12-10 84.416
2026-12-08 86.044
2026-12-07 85.771
2026-12-06 84.84
2026-12-04 84.539
2026-12-03 84.114
2026-12-02 84.717
2026-12-01 85.36
2026-11-30 86.127
2026-11-28 86.414
2026-11-26 84.429
2026-11-24 84.867
2026-11-23 85.73
2026-11-22 84.607
2026-11-20 83.553
2026-11-19 83.854
2026-11-18 83.649
2026-11-17 84.279
2026-11-16 84.21
2026-11-14 84.648
2026-11-13 84.593
2026-11-12 85.155
2026-11-11 84.799
2026-11-10 84.785
2026-11-09 85.059
2026-11-08 84.8
2026-11-07 85.853
2026-11-06 84.73
2026-11-05 84.854
2026-11-04 84.388
2026-11-03 83.882
2026-11-02 84.019
2026-11-01 83.745
2026-10-31 84.416
2026-10-30 84.785
2026-10-28 85.073
2026-10-27 85.593
2026-10-25 85.825"""
m={l.split()[0]:float(l.split()[1])*2.20462 for l in raw.splitlines()}
d=dt.date(2026,10,25);last=None;t=[]
while d<=dt.date(2026,12,11):
    k=d.isoformat()
    if k in m:last=m[k]
    t.append(last if not t else t[-1]+0.1*(last-t[-1]));d+=dt.timedelta(1)
tw=t[-1];rate=(t[-1]-t[-15])/14*7
print(tw,rate)
r=[77,73,74,69,77,81,88,81];s=[82,87,82,68,73,73,75,80]
rc=dict(activity_balance=99,body_temperature=97,hrv_balance=76,previous_day_activity=73,previous_night=85,recovery_index=72,resting_heart_rate=92,sleep_balance=67,sleep_regularity=80)
sc=dict(deep_sleep=95,efficiency=90,latency=89,rem_sleep=71,restfulness=86,timing=100,total_sleep=65)
if rate<-0.2:
    days=(tw-155)/(-rate)*7;p=(dt.date(2026,12,11)+dt.timedelta(days)).isoformat();on=p<="2027-06-01"
else:p="not on current pace";on=False
focus=f"Readiness 81, sleep 80: recovered, train. Weight trend {tw:.1f} lb at {rate:+.2f} lb/wk, flat for 6+ weeks; 155 by June needs ~1 lb/wk down. Last lift was Dec 6 (5 days ago) and nothing is logged in FoodNoms yet today. Lift next and hold to the calorie target."
P=dict(date="2026-12-11",focus=focus,readiness=dict(score=81,trend=r,contributors=rc),sleep=dict(score=80,trend=s,contributors=sc),
nutrition=dict(calories_logged=0,calories_target=1752.91,protein_logged=0,protein_target=150,water_logged=0,water_target=125),
training=dict(sessions_7d=1,last_workout=dict(date="2026-12-06",title="Full Body 1")),
weight=dict(latest=round(84.484*2.20462,1),prior=round(84.8*2.20462,1),unit="lb"),
trend=dict(trend_weight=round(tw,1),weekly_rate_lb=round(rate,2),goal_weight=155,goal_date="2027-06-01",projected_goal_date=p,on_pace=on,note="EMA trend (Happy Scale-style, 0.1 smoothing) over 45 days."),
streak=dict(current_streak=24,status="Push",message="Readiness 81 and five days since your last lift: body's ready. The gap was recovery, not a miss; get a session in tomorrow."))
print(subprocess.run(["python3","build_dashboard.py",json.dumps(P)],capture_output=True,text=True))
