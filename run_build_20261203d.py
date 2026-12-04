import json,subprocess
P=json.load(open("cron_payload_20261203c.json"))
P["nutrition"].update(calories_logged=1634.66,protein_logged=158.28,water_logged=48.18)
json.dump(P,open("cron_payload_20261203d.json","w"))
r=subprocess.run(["python3","build_dashboard.py",json.dumps(P)],capture_output=True,text=True)
print(r.returncode,r.stdout[-300:],r.stderr[-300:])
