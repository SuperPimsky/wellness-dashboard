import json,subprocess,datetime as dt
w={"2026-10-19":86.003,"2026-10-20":86.387,"2026-10-21":86.14,"2026-10-22":86.031,"2026-10-23":85.456,"2026-10-24":86.332,"2026-10-25":85.825,"2026-10-27":85.593,"2026-10-28":85.073,"2026-10-30":84.785,"2026-10-31":84.416,"2026-11-01":83.745,"2026-11-02":84.019,"2026-11-03":83.882,"2026-11-04":84.388,"2026-11-05":84.854,"2026-11-06":84.73,"2026-11-07":85.853,"2026-11-08":84.833,"2026-11-09":85.059,"2026-11-10":84.785,"2026-11-11":84.799,"2026-11-12":85.155,"2026-11-13":84.593,"2026-11-14":84.648,"2026-11-16":84.21,"2026-11-17":84.279,"2026-11-18":83.649,"2026-11-19":83.854,"2026-11-20":83.553,"2026-11-22":84.607,"2026-11-23":85.73,"2026-11-24":84.867,"2026-11-26":84.429,"2026-11-28":86.414,"2026-11-30":86.127,"2026-12-01":85.36,"2026-12-02":84.717,"2026-12-03":84.114}
d=dt.date(2026,10,19);last=None;t=[]
while d<=dt.date(2026,12,3):
    k=d.isoformat();last=w.get(k,last)*1 if k in w else last
    a=last*2.20462
    t.append(a if not t else t[-1]+0.1*(a-t[-1])); d+=dt.timedelta(1)
rate=(t[-1]-t[-15])/14*7
print(t[-1],t[-15],rate)
P=json.load(open("cron_payload_20261203b.json"))
P["readiness"]["trend"]=[89,80,87,75,81,81,72,80]
P["weight"]={"latest":185.4,"prior":round(83.854*2.20462,1),"unit":"lb"}
P["trend"].update(trend_weight=round(t[-1],1),weekly_rate_lb=round(rate,2),projected_goal_date="not on current pace",on_pace=False,note="EMA trend roughly flat over 14 days; goal needs ~1 lb/wk.")
P["nutrition"].update(calories_logged=997.66,protein_logged=124.68,water_logged=48.18)
P["focus"]=f"Weight trend is flat ({t[-1]:.1f} lb, {rate:+.2f} lb/wk) against a 155 lb June goal — that's the real gap, not recovery. Readiness 80 and 7 days since your last Hevy session: today is a good day to train."
json.dump(P,open("cron_payload_20261203c.json","w"))
print(subprocess.run(["python3","build_dashboard.py",json.dumps(P)],capture_output=True,text=True))
