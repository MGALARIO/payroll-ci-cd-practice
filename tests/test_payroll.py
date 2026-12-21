"""
Unit tests for payroll.py executed automatically by GitHub Actions CI.
"""

import pytest

from payroll import calculate_gross_pay, calculate_net_pay


def test_regular_gross_pay():
    # 40 hours * 200 = 8000
    assert calculate_gross_pay(40, 200) == 8000.0


def test_overtime_gross_pay():
    # 40 * 200 (8000) + 5 * 300 (1500) = 9500
    assert calculate_gross_pay(45, 200) == 9500.0


def test_negative_input_raises_error():
    with pytest.raises(ValueError):
        calculate_gross_pay(-5, 200)


def test_net_pay_default_tax():
    # 10000 with 10% tax = 9000
    assert calculate_net_pay(10000) == 9000.0
