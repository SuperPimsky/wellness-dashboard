import json, subprocess
d = json.load(open('payload_20261216_1234.json'))
d['nutrition'].update(calories_logged=140, calories_target=1752.91, protein_logged=2, protein_target=150, water_logged=12, water_target=125)
d['focus'] = d['focus'].replace("Nothing logged in FoodNoms yet today; log it", "Only 140 kcal logged in FoodNoms so far today; log meals")
json.dump(d, open('payload_20261216_1636.json', 'w'))
print(d['readiness']['score'], d['training'], d['nutrition'])
subprocess.run(['python3', 'build_dashboard.py', json.dumps(d)], check=True)
