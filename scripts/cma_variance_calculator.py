#!/usr/bin/env python3
"""
CMA Part 1 Standard Cost Variance & CMA Part 2 CVP / Operating Leverage Calculator.
Zero external dependencies (Python 3 standard library only).

Reference guides:
- https://www.miloprep.com/cma/learn/part-1-flexible-budgets-and-variance-narratives
- https://www.miloprep.com/cma/learn/part-2-cvp-and-operating-leverage
"""


def label(val: float) -> str:
    """Positive = Favorable (F), Negative = Unfavorable (U)."""
    tag = "F" if val >= 0 else "U"
    return f"${abs(val):,.2f} {tag}"


def run_standard_cost_variances() -> None:
    print("=== CMA PART 1: STANDARD COST VARIANCE ANALYSIS ===")
    # Flexible budget output: 1,000 finished units produced
    actual_units = 1_000

    # 1. Direct Materials (DM): Std = 3.0 lbs/unit @ $5.00/lb
    # Purchased 3,200 lbs @ $5.15/lb; Used 3,100 lbs in production
    dm_std_price = 5.00
    dm_act_price = 5.15
    dm_qty_purchased = 3_200
    dm_qty_used = 3_100
    dm_std_qty_allowed = actual_units * 3.0

    dm_price_var = (dm_std_price - dm_act_price) * dm_qty_purchased  # Isolated at purchase
    dm_usage_var = (dm_std_qty_allowed - dm_qty_used) * dm_std_price

    # 2. Direct Labor (DL): Std = 2.0 hrs/unit @ $24.00/hr; Actual = 1,950 hrs @ $24.80/hr
    dl_std_rate = 24.00
    dl_act_rate = 24.80
    dl_act_hrs = 1_950
    dl_std_hrs_allowed = actual_units * 2.0

    dl_rate_var = (dl_std_rate - dl_act_rate) * dl_act_hrs
    dl_eff_var = (dl_std_hrs_allowed - dl_act_hrs) * dl_std_rate
    dl_total_var = (dl_std_hrs_allowed * dl_std_rate) - (dl_act_hrs * dl_act_rate)
    assert abs((dl_rate_var + dl_eff_var) - dl_total_var) < 1e-9

    # 3. Variable Overhead (VOH): Applied on DLH @ $6.00/DLH; Actual VOH = $11,400
    voh_std_rate = 6.00
    voh_actual = 11_400.0
    voh_spending_var = (dl_act_hrs * voh_std_rate) - voh_actual
    voh_eff_var = (dl_std_hrs_allowed - dl_act_hrs) * voh_std_rate
    voh_total_var = (dl_std_hrs_allowed * voh_std_rate) - voh_actual
    assert abs((voh_spending_var + voh_eff_var) - voh_total_var) < 1e-9

    # 4. Fixed Overhead (FOH): Budgeted = $22,000 for 1,100 units ($10/DLH @ 2 DLH/unit)
    # Actual FOH = $22,600; Applied FOH = 2,000 std DLH * $10/DLH = $20,000
    foh_budget = 22_000.0
    foh_actual = 22_600.0
    foh_std_rate = 10.00
    foh_applied = dl_std_hrs_allowed * foh_std_rate
    foh_spending_var = foh_budget - foh_actual
    foh_volume_var = foh_applied - foh_budget
    foh_total_var = foh_applied - foh_actual
    assert abs((foh_spending_var + foh_volume_var) - foh_total_var) < 1e-9

    print(f"DM Purchase Price Variance: {label(dm_price_var)}")
    print(f"DM Quantity/Usage Variance: {label(dm_usage_var)}")
    print(f"DL Rate Variance:           {label(dl_rate_var)}")
    print(f"DL Efficiency Variance:     {label(dl_eff_var)}")
    print(f"DL Total Variance:          {label(dl_total_var)}")
    print(f"VOH Spending Variance:      {label(voh_spending_var)}")
    print(f"VOH Efficiency Variance:    {label(voh_eff_var)}")
    print(f"FOH Spending Variance:      {label(foh_spending_var)}")
    print(f"FOH Production-Volume Var:  {label(foh_volume_var)}")


def run_cvp_and_operating_leverage() -> None:
    print("\n=== CMA PART 2: CVP, BREAKEVEN & DEGREE OF OPERATING LEVERAGE ===")
    price = 120.0
    var_cost = 72.0
    fixed_costs = 360_000.0
    current_units = 10_000
    target_after_tax = 126_000.0
    tax_rate = 0.30

    cm_unit = price - var_cost
    cm_ratio = cm_unit / price
    breakeven_units = fixed_costs / cm_unit
    breakeven_sales = fixed_costs / cm_ratio

    target_pre_tax = target_after_tax / (1.0 - tax_rate)
    units_for_target = (fixed_costs + target_pre_tax) / cm_unit

    total_cm = cm_unit * current_units
    ebit = total_cm - fixed_costs
    dol = total_cm / ebit
    margin_of_safety_pct = (current_units - breakeven_units) / current_units

    assert abs(breakeven_units - 7_500.0) < 1e-9
    assert abs(dol - 4.0) < 1e-9

    print(f"Unit Contribution Margin:   ${cm_unit:,.2f} ({cm_ratio * 100:.1f}% CM ratio)")
    print(f"Breakeven Volume:           {breakeven_units:,.0f} units (${breakeven_sales:,.2f} sales)")
    print(f"Units for $126k After-Tax:  {units_for_target:,.0f} units (Pre-tax target: ${target_pre_tax:,.2f})")
    print(f"Operating Income (10k u):   ${ebit:,.2f}")
    print(f"Degree of Operating Lev:    {dol:.2f}x  (10% sales rise -> +{dol * 10:.1f}% EBIT)")
    print(f"Margin of Safety:           {margin_of_safety_pct * 100:.1f}%")


if __name__ == "__main__":
    run_standard_cost_variances()
    run_cvp_and_operating_leverage()
