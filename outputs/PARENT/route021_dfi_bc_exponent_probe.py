#!/usr/bin/env python3
"""Exact exponent audit for Parent Route021.

Zero-small-parameter model of the ABL Type-II critical range:
    Q = x^(1/2), N0 = x^nu, M0 = x/N0,
    H' = x^nu,
    M_DFI ~ N_DFI ~ Q*N0,
    ||alpha||_2 ||beta||_2 ~ x^(1/2),
    A_eff <= x^(1+2nu).

Checks the DFI Theorem 2 and Bettin-Chandee replacement thresholds.
This is an exponent diagnostic, not a Goldbach computation.
"""
from fractions import Fraction as F


def dfi2_ratio(nu):
    total = F(1,2) + F(3,8)*(1+2*nu) + F(11,48)*(F(1,2)+nu)
    return total - 1


def bc1_ratio(nu):
    total = F(1,2)+nu/F(2) + F(7,20)*(1+3*nu) + F(1,4)*(F(1,2)+nu)
    return total - (1+nu)


def bc2_ratio(nu):
    total = F(1,2)+nu/F(2) + F(3,8)*(1+3*nu) + F(1,8)*(F(1,2)+2*nu)
    return total - (1+nu)

# Closed forms.
for num in range(0, 25):
    nu = F(num,100)
    assert dfi2_ratio(nu) == -F(1,96)+F(47,48)*nu
    assert bc1_ratio(nu) == -F(1,40)+F(4,5)*nu
    assert bc2_ratio(nu) == -F(1,16)+F(7,8)*nu

assert dfi2_ratio(F(1,94)) == 0
assert bc1_ratio(F(1,32)) == 0
assert bc2_ratio(F(1,14)) == 0

nu=F(1,5)
print('nu = 1/5')
print('DFI2/trivial exponent gap =', dfi2_ratio(nu), float(dfi2_ratio(nu)))
print('BC term1/trivial exponent gap =', bc1_ratio(nu), float(bc1_ratio(nu)))
print('BC term2/trivial exponent gap =', bc2_ratio(nu), float(bc2_ratio(nu)))
print('DFI2 power saving iff nu < 1/94')
print('BC term1 power saving iff nu < 1/32')
print('BC term2 power saving iff nu < 1/14')
print('PASS')
