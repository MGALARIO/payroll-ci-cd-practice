"""
Simple Payroll Calculator module for practicing CI/CD with GitHub Actions.
"""


def calculate_gross_pay(hours_worked: float, hourly_rate: float) -> float:
    """Calculate gross pay with 1.5x overtime for hours over 40."""
    if hours_worked < 0 or hourly_rate < 0:
        raise ValueError("Hours worked and hourly rate must be non-negative.")

    if hours_worked <= 40:
        return round(hours_worked * hourly_rate, 2)

    regular_pay = 40 * hourly_rate
    overtime_hours = hours_worked - 40
    overtime_pay = overtime_hours * (hourly_rate * 1.5)
    return round(regular_pay + overtime_pay, 2)


def calculate_net_pay(gross_pay: float, tax_rate: float = 0.10) -> float:
    """Calculate net pay after deducting a flat tax rate."""
    if gross_pay < 0:
        raise ValueError("Gross pay must be non-negative.")
    if not 0 <= tax_rate <= 1:
        raise ValueError("Tax rate must be between 0 and 1.")

    return round(gross_pay * (1 - tax_rate), 2)
