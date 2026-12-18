import json, subprocess
p = json.load(open('payload_20261218_0052.json'))
r = [81, 81, 82, 82, 80, 86, 82]
s = [80, 90, 73, 80, 68, 82, 73]
rc = {"activity_balance": 87, "body_temperature": 87, "hrv_balance": 68, "previous_day_activity": 83, "previous_night": 67, "recovery_index": 54, "resting_heart_rate": 84, "sleep_balance": 76, "sleep_regularity": 88}
sc = {"deep_sleep": 95, "efficiency": 65, "latency": 1, "rem_sleep": 90, "restfulness": 52, "timing": 100, "total_sleep": 85}
d = {"date": "2026-12-18",
 "focus": "Readiness 82, but last night's sleep was choppy (score 73, restfulness 52, efficiency 65) and HRV balance is the weakest contributor at 68. Only 1 session in 7 days (last Dec 13): you're recovered enough for a normal lift today. Weight trend 186.5 is inside the Dec 31 band (185.0-187.5), but the pace is slow.",
 "readiness": {"score": 82, "trend": r, "contributors": rc},
 "sleep": {"score": 73, "trend": s, "contributors": sc},
 "nutrition": {"calories_logged": 0, "calories_target": 1752.9, "protein_logged": 0, "protein_target": 150, "water_logged": 0, "water_target": 125},
 "training": {"sessions_7d": 1, "last_workout": {"date": "2026-12-13", "title": "Full Body 2"}},
 "weight": {"latest": 186.0, "prior": 186.4, "unit": "lb"},
 "trend": {"trend_weight": 186.5, "weekly_rate_lb": -0.33, "goal_weight": 155, "goal_date": "2027-07-31", "projected_goal_date": "not on current pace", "on_pace": True,
  "note": "Dec 31 band 185.0-187.5. 14-day rate -0.33 lb/wk, but the 28-day rate is +0.2 (gaining): they disagree in sign."},
 "streak": {"current_streak": p['streak']['current_streak'], "status": "Push",
  "message": "Five days since your last lift and readiness is 82: body's ready. The gap was fine, rest counts, so go get one in today."}}
json.dump(d, open('payload_20261218_0454.json', 'w'))
print(p['streak'])
print(subprocess.run(['python3', 'build_dashboard.py', json.dumps(d)], capture_output=True, text=True))
