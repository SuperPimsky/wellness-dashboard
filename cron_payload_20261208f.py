import json,subprocess,datetime as dt
raw="""12-08 86.044
12-07 85.771
12-06 84.84
12-04 84.539
12-03 84.114
12-02 84.717
12-01 85.36
11-30 86.127
11-28 86.414
11-26 84.429
11-24 84.867
11-23 85.73
11-22 84.607
11-20 83.553
11-19 83.854
11-18 83.649
11-17 84.279
11-16 84.21
11-14 84.648
11-13 84.593
11-12 85.155
11-11 84.799
11-10 84.785
11-09 85.059
11-08 84.703
11-07 85.853
11-06 84.73
11-05 84.854
11-04 84.388
11-03 83.882
11-02 84.019
11-01 83.745
10-31 84.416
10-30 84.785
10-28 85.073
10-27 85.593
10-25 85.825
10-24 86.332"""
d={}
for l in raw.splitlines():
    k,v=l.split();d[dt.date(2026,int(k[:2]),int(k[3:]))]=float(v)*2.20462
s=dt.date(2026,10,24);e=dt.date(2026,12,8);cur=None;last=None;tr=[]
x=s
while x<=e:
    if x in d:last=d[x]
    cur=last if cur is None else cur+0.1*(last-cur)
    tr.append(cur);x+=dt.timedelta(1)
t=tr[-1];rate=(t-tr[-15])/14*7
print(t,rate,d[e],d[e-dt.timedelta(14)] if e-dt.timedelta(14) in d else None)
P=json.load(open("cron_payload_20261208e.json"))
P["nutrition"].update(calories_logged=685.04,protein_logged=65.18,water_logged=22.87)
P["weight"]={"latest":round(d[e],1),"prior":round(d[dt.date(2026,11,24)],1),"unit":"lb"}
P["trend"].update(trend_weight=round(t,1),weekly_rate_lb=round(rate,2))
P["focus"]=f"Trend weight {t:.1f} lb, {rate:+.2f} lb/wk, against a 155 lb June goal that needs about -1 lb/wk: that's the gap to close. Readiness 77, sleep 73 (latency and REM weak), so normal training is fine. Intake so far 685 kcal / 65 g protein of 1753 / 150 g."
json.dump(P,open("cron_payload_20261208f.json","w"))
r=subprocess.run(["python3","build_dashboard.py",json.dumps(P)],capture_output=True,text=True);print(r.stdout[-200:],r.stderr[-200:])
