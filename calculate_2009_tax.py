"""
calculate_2009_tax.py

Refactored calculation of 2009 U.S. federal tax rates (marginal tax calculation).
Provides:
- calculate_tax(status, income) -> float
- CLI-friendly main() with input validation
- Example unit-test-able API

Status mapping:
0 = Single
1 = Married Filing Jointly or Qualified Widow(er)
2 = Married Filing Separately
3 = Head of Household
"""

from typing import List, Dict


# 2009 tax brackets (upper bounds for each bracket except the final open-ended bracket)
# Each list contains thresholds for the 10%, 15%, 25%, 28%, 33% brackets.
_BRACKETS: Dict[int, List[float]] = {
    0: [8350, 33950, 82250, 171550, 372950],   # Single
    1: [16700, 67900, 137050, 208850, 372950], # Married Filing Jointly
    2: [8350, 33950, 68525, 104425, 186475],   # Married Filing Separately
    3: [11950, 45500, 117450, 190200, 372950], # Head of Household
}

_RATES: List[float] = [0.10, 0.15, 0.25, 0.28, 0.33, 0.35]


def calculate_tax(status: int, income: float) -> float:
    """
    Calculate tax for a given filing status and taxable income using 2009 brackets.

    Args:
        status: 0..3 corresponding to filing status (see module docstring).
        income: Taxable income (must be >= 0).

    Returns:
        Calculated tax as a float.

    Raises:
        ValueError if status is invalid or income is negative.
    """
    if status not in _BRACKETS:
        raise ValueError(f"Invalid filing status: {status}. Must be one of {list(_BRACKETS.keys())}.")
    if income < 0:
        raise ValueError("Income must be non-negative.")

    thresholds = _BRACKETS[status]
    tax = 0.0
    prev = 0.0

    # Handle all defined thresholds (apply the corresponding marginal rate to the amount within each tier)
    for i, upper in enumerate(thresholds):
        if income <= prev:
            break
        taxable_in_this_bracket = min(income, upper) - prev
        if taxable_in_this_bracket > 0:
            tax += taxable_in_this_bracket * _RATES[i]
        prev = upper

    # If income exceeds the final threshold, tax the remainder at the highest rate
    if income > prev:
        tax += (income - prev) * _RATES[-1]

    return tax


def format_currency(value: float) -> str:
    return f"${value:,.2f}"


def main() -> None:
    print("Filing Statuses:")
    print("0: Single")
    print("1: Married Filing Jointly or Qualified Widow(er)")
    print("2: Married Filing Separately")
    print("3: Head of Household")

    try:
        status_input = input("Enter the filing status (0, 1, 2, or 3): ").strip()
        status = int(status_input)
        income_input = input("Enter the taxable income: ").strip().replace(",", "")
        income = float(income_input)
    except ValueError:
        print("Invalid input. Please enter a valid integer for status and a numeric income (e.g., 52350.75).")
        return

    try:
        tax = calculate_tax(status, income)
    except ValueError as exc:
        print(f"Error: {exc}")
        return

    print(f"Your total tax is: {format_currency(tax)}")


if __name__ == "__main__":
    main()