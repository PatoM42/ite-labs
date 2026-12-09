"""Checks of the motion screw design.

Each function compares a calculated value with its limit and returns True (OK) or False.
"""



## Checks
def pressure_check(p, p_D):
    """Return True if the thread pressure p is not higher than the allowable p_D, otherwise False."""

    return p <= p_D;



def strength_check(k, k_min):
    """Return True if the thread strength k is not lower than the minimum k_min, otherwise False."""

    return k >= k_min;



def self_locking_check(gamma, phi):
    """Return True if the thread is self-locking, otherwise False."""
    
    return gamma < phi;
