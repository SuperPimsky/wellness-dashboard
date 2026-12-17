import json, subprocess
d = json.load(open('payload_20261217_1246.json'))
d['focus'] = "Readiness 82, sleep 73 (restfulness 52, HRV balance 68 soft). 4 days since Full Body 2, 1 session in 7: a moderate lift fits. Nothing logged in FoodNoms as of 4:48 pm; log today, protein target 150 g. Trend weight 186.5 is inside the Dec 31 band (185.0-187.5)."
json.dump(d, open('payload_20261217_1648.json', 'w'))
r = subprocess.run(['python3', 'build_dashboard.py', json.dumps(d)], capture_output=True, text=True)
print(r.returncode, r.stdout[-200:], r.stderr[-300:])
