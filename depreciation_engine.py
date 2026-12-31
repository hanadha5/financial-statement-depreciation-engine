import matplotlib.pyplot as plt
import numpy as np

def straight_line(cost: float, salvage: float, life: int, first_year_months: int = 12) -> list[float]:
    annual = (cost - salvage) / life
    if first_year_months == 12:
        return [round(annual, 2)] * life
    y1 = round(annual * (first_year_months / 12.0), 2)
    final_yr = round((cost - salvage) - y1 - annual * (life - 1), 2)
    return [y1] + [round(annual, 2)] * (life - 1) + ([final_yr] if final_yr > 0 else [])

def double_declining_balance(cost: float, salvage: float, life: int, first_year_months: int = 12) -> list[float]:
    rate = 2.0 / life
    nbv = cost
    schedule = []
    periods = life if first_year_months == 12 else life + 1
    for yr in range(periods):
        factor = (first_year_months / 12.0) if yr == 0 else 1.0
        dep = min(nbv * rate * factor, max(0.0, nbv - salvage))
        schedule.append(round(dep, 2))
        nbv -= dep
    return schedule

def units_of_production(cost: float, salvage: float, total_units: int, yearly_units: list[int]) -> list[float]:
    per_unit = (cost - salvage) / total_units
    nbv = cost
    schedule = []
    for u in yearly_units:
        dep = min(u * per_unit, max(0.0, nbv - salvage))
        schedule.append(round(dep, 2))
        nbv -= dep
    return schedule

def disposal_journal_entry(cost: float, accum_dep: float, cash_proceeds: float) -> dict:
    nbv = round(cost - accum_dep, 2)
    gain_loss = round(cash_proceeds - nbv, 2)
    lines = [{"account": "Cash", "debit": round(cash_proceeds, 2), "credit": 0.0}]
    lines.append({"account": "Accumulated Depreciation - Equipment", "debit": round(accum_dep, 2), "credit": 0.0})
    if gain_loss < 0:
        lines.append({"account": "Loss on Disposal of Equipment", "debit": abs(gain_loss), "credit": 0.0})
    lines.append({"account": "Equipment", "debit": 0.0, "credit": round(cost, 2)})
    if gain_loss > 0:
        lines.append({"account": "Gain on Disposal of Equipment", "debit": 0.0, "credit": gain_loss})
    return {"net_book_value": nbv, "gain_or_loss": gain_loss, "journal_lines": lines}

def plot_comparison(cost=120000.0, salvage=15000.0, life=5):
    years = np.arange(1, life + 1)
    sl = straight_line(cost, salvage, life)
    ddb = double_declining_balance(cost, salvage, life)
    uop = units_of_production(cost, salvage, 100000, [28000, 25000, 20000, 15000, 12000])

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.5))
    w = 0.25
    ax1.bar(years - w, sl, width=w, label="Straight-Line", color="#0f172a")
    ax1.bar(years, ddb, width=w, label="Double-Declining", color="#10b981")
    ax1.bar(years + w, uop, width=w, label="Units-of-Production", color="#38bdf8")
    ax1.set_title("NorthStar Retail Corp. — Annual Depreciation ($)")
    ax1.set_xlabel("Fiscal Year")
    ax1.set_ylabel("Expense ($ CAD)")
    ax1.legend()

    for label, sched, col in [("SL", sl, "#0f172a"), ("DDB", ddb, "#10b981"), ("UoP", uop, "#38bdf8")]:
        nbv = [cost - sum(sched[:i+1]) for i in range(life)]
        ax2.plot(years, nbv, marker="o", label=f"{label} NBV", color=col, linewidth=2)
    ax2.axhline(salvage, color="#ef4444", linestyle="--", label="Salvage Floor ($15k)")
    ax2.set_title("Net Book Value Trajectory ($)")
    ax2.set_xlabel("Fiscal Year")
    ax2.legend()

    plt.tight_layout()
    plt.savefig("depreciation_comparison.png", dpi=150)

if __name__ == "__main__":
    plot_comparison()
    print("Sample Year-3 DDB Disposal:", disposal_journal_entry(120000.0, 94080.0, 30000.0))
