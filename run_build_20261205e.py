import json,subprocess
P=json.load(open("cron_payload_20261205d.json"))
P["nutrition"].update(calories_logged=1357.45,protein_logged=84.21,water_logged=35.26)
json.dump(P,open("cron_payload_20261205e.json","w"))
r=subprocess.run(["python3","build_dashboard.py",json.dumps(P)],capture_output=True,text=True);print(r.stdout[-200:],r.stderr[-200:])
