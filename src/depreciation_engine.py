import csv

total_noncash_dep = 0.0
with open('data/northstar_fixed_assets.csv') as f:
    for r in csv.DictReader(f):
        cost, salv, yrs, m = float(r['cost']), float(r['salvage']), int(r['useful_life_yrs']), r['method']
        yr1 = (cost * (2.0 / yrs)) if m == 'DDB' else ((cost - salv) / yrs)
        total_noncash_dep += yr1
        print(f"{r['asset_id']} | {r['asset_name']} ({m}): Year-1 Dep = ${yr1:,.2f}")
print(f"\nOperating Cash Flow Non-Cash Depreciation Add-Back: ${total_noncash_dep:,.2f}")
