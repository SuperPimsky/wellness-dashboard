import json,subprocess,datetime as dt,re
raw=open('/dev/stdin').read() if False else None
src=open('calc_20261203c.py').read()
w=eval(re.search(r'w=(\{.*?\})\n',src,re.S).group(1))
w.update({"2026-12-04":84.539,"2026-12-06":84.84})
w["2026-11-08"]=84.703
d=dt.date(2026,10,19);last=None;t=[]
while d<=dt.date(2026,12,7):
    k=d.isoformat()
    if k in w:last=w[k]
    a=last*2.20462
    t.append(a if not t else t[-1]+0.1*(a-t[-1]));d+=dt.timedelta(1)
rate=(t[-1]-t[-15])/14*7
print(t[-1],rate)
P=json.load(open("cron_payload_20261206e.json"))
P["date"]="2026-12-07"
P["nutrition"].update(calories_logged=0,protein_logged=0,water_logged=0)
P["weight"]={"latest":187.0,"prior":189.0,"unit":"lb"}
P["trend"].update(trend_weight=round(t[-1],1),weekly_rate_lb=round(rate,2))
P["training"]["sessions_7d"]=1
P["focus"]="Readiness 74 and sleep 82 are fine, and you lifted yesterday. The real gap is the scale: trend weight %.1f lb, %+.2f lb/wk, against a 155 lb June goal that needs about -1 lb/wk. Nothing logged yet today; target is 1753 kcal and 150 g protein."%(t[-1],rate)
P["streak"]["message"]="Full-body session yesterday and solid recovery. A lighter day today is the right call, and the streak holds."
json.dump(P,open("cron_payload_20261207.json","w"))
r=subprocess.run(["python3","build_dashboard.py",json.dumps(P)],capture_output=True,text=True);print(r.stdout[-200:],r.stderr[-200:])
