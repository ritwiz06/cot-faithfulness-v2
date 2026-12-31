"""Research v2's one rounding rule for every number a table, figure or text shows (Ritik, Dec 31): exact halves round
away from zero (46.25 -> 46.3, -0.625 -> -0.63), and everything else to the nearest.

Python's round() and format() round an exact binary half to even (46.25 -> 46.2) and judge a decimal half by its
binary value (2.675, stored as 2.67499..., -> 2.67). Here a float is first read at 12 significant digits, so a value
that is a half as written counts as one, then rounded half away from zero (decimal's ROUND_HALF_UP). Twelve digits
absorb float noise (0.1 + 0.2) and are more than any reported number carries.

Storage rounding in result files (4 or 6 decimals) and the job code Sol runs are not display rounding and keep their
own (STATE question 42, decided autonomously on Dec 31).

  half_away(x, nd=None)   like round(x, nd): an int when nd is None, else a float
  fmt(x, nd, sign=False)  the rounded value with nd decimals as text, '+' before a positive value when sign
"""
import math
from decimal import ROUND_HALF_UP, Decimal

DIGITS = 12


def _quantized(x, nd):
    q = Decimal(1).scaleb(-nd)
    return Decimal(format(float(x), f".{DIGITS}g")).quantize(q, rounding=ROUND_HALF_UP)


def half_away(x, nd=None):
    """x rounded to nd decimals (to an int when nd is None), exact halves away from zero."""
    if isinstance(x, int) and not isinstance(x, bool):
        return x
    if not math.isfinite(x):
        return x
    d = _quantized(x, 0 if nd is None else nd)
    return int(d) if nd is None else float(d)


def fmt(x, nd, sign=False):
    """x as text with nd decimals, exact halves away from zero; '+' before a value that isn't negative when sign."""
    if not math.isfinite(x):
        return format(x, "+" if sign else "")
    return format(_quantized(x, nd), "+" if sign else "")
