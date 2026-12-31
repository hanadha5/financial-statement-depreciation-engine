import pytest
from depreciation_engine import straight_line, double_declining_balance, units_of_production, disposal_journal_entry

def test_salvage_floor_and_partial_year_proration():
    cost, salvage, life = 120000.0, 15000.0, 5
    assert pytest.approx(sum(straight_line(cost, salvage, life)), 0.01) == 105000.0
    assert pytest.approx(sum(straight_line(cost, salvage, life, first_year_months=6)), 0.01) == 105000.0
    assert pytest.approx(sum(double_declining_balance(cost, salvage, life)), 0.01) == 105000.0
    assert pytest.approx(sum(units_of_production(cost, salvage, 100000, [28000, 25000, 20000, 15000, 12000])), 0.01) == 105000.0

def test_disposal_journal_entry_balances_debits_and_credits():
    je = disposal_journal_entry(cost=120000.0, accum_dep=94080.0, cash_proceeds=30000.0)
    total_debits = sum(line["debit"] for line in je["journal_lines"])
    total_credits = sum(line["credit"] for line in je["journal_lines"])
    assert pytest.approx(total_debits, 0.01) == total_credits
    assert je["gain_or_loss"] == 4080.0
