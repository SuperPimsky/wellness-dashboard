import json, subprocess
P = json.load(open("cron_payload_20261206d.json"))
P["nutrition"].update(calories_logged=958.32, protein_logged=68.09, water_logged=30.49)
P["focus"] = "Recovery is fine (readiness 74, sleep 82) and you lifted today. The issue is the scale: trend weight %s lb, moving %+.2f lb/wk, so 155 lb by June needs a real deficit. Tonight: ~795 kcal and ~82 g protein left to hit target." % (P["trend"]["trend_weight"], P["trend"]["weekly_rate_lb"])
json.dump(P, open("cron_payload_20261206e.json", "w"))
r = subprocess.run(["python3", "build_dashboard.py", json.dumps(P)], capture_output=True, text=True)
print(r.stdout[-200:], r.stderr[-200:])
