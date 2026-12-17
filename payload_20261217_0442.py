import json,subprocess
d=json.load(open('payload_20261217_0040.json'))
d['date']='2026-12-17'
d['trend']['note']='Dec 31 band 185.0-187.5; 14-day rate -0.36 lb/wk, but 28-day rate is +0.16 (sign disagrees), so the loss is recent, not yet established.'
json.dump(d,open('payload_20261217_0442.json','w'))
print(d['trend'])
subprocess.run(['python3','build_dashboard.py',json.dumps(d)],check=True)
