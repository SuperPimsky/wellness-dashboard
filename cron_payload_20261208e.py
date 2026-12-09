import json,subprocess
P=json.load(open("cron_payload_20261208d.json"))
P["readiness"]["contributors"]={"activity_balance":93,"body_temperature":100,"hrv_balance":74,"previous_day_activity":75,"previous_night":66,"recovery_index":43,"resting_heart_rate":100,"sleep_balance":77,"sleep_regularity":77}
P["sleep"]["score"]=73;P["sleep"]["trend"]=[66,66,78,82,87,82,68,73]
P["sleep"]["contributors"]={"deep_sleep":96,"efficiency":86,"latency":24,"rem_sleep":46,"restfulness":88,"timing":100,"total_sleep":69}
P["focus"]=P["focus"].replace("Sleep 68","Sleep 73")
json.dump(P,open("cron_payload_20261208e.json","w"))
r=subprocess.run(["python3","build_dashboard.py",json.dumps(P)],capture_output=True,text=True);print(r.stdout[-200:],r.stderr[-200:])
