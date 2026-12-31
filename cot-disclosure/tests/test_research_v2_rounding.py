"""Research v2's one rounding rule (Ritik, Dec 31): exact halves round away from zero, through one helper.

Python's round() and format() round an exact binary half to even (46.25 -> 46.2) and judge a decimal half by its
binary value (2.675 -> 2.67); the helper rounds both as written, away from zero."""
import math
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "research_v2"))

import rounding  # noqa: E402


@pytest.mark.parametrize("x, nd, want", [
    (46.25, 1, 46.3), (56.25, 1, 56.3), (96.25, 1, 96.3), (81.25, 1, 81.3),   # exact binary halves, even below
    (0.3625 * 100, 1, 36.3), (0.8125 * 100, 1, 81.3),                       # the drafts README's cases
    (2.675, 2, 2.68),                                                      # a decimal half stored a hair below
    (-0.625, 2, -0.63), (0.625, 2, 0.63), (-46.25, 1, -46.3),              # away from zero on both sides
    (36.24, 1, 36.2), (36.2499, 1, 36.2), (36.26, 1, 36.3),                # not halves: nearest, as before
    (0.1 + 0.2, 2, 0.3),
])
def test_half_away_rounds_exact_halves_away_from_zero(x, nd, want):
    assert rounding.half_away(x, nd) == want


def test_half_away_without_digits_gives_an_int_like_round():
    assert rounding.half_away(2.5) == 3 and isinstance(rounding.half_away(2.5), int)
    assert rounding.half_away(-2.5) == -3
    assert rounding.half_away(12.5) == 13          # round() gives 12
    assert rounding.half_away(0.4) == 0


def test_half_away_passes_ints_and_non_finite_values_through():
    assert rounding.half_away(7, 2) == 7
    assert math.isnan(rounding.half_away(float("nan"), 1))
    assert rounding.half_away(float("inf"), 1) == float("inf")


@pytest.mark.parametrize("x, nd, sign, want", [
    (0.8125 * 100, 1, False, "81.3"), (46.25, 1, False, "46.3"), (12.5, 0, False, "13"),
    (-0.625, 2, True, "-0.63"), (0.625, 2, True, "+0.63"), (0.0, 1, True, "+0.0"),
    (0.0625, 3, False, "0.063"), (52.7, 2, False, "52.70"), (214.389, 2, False, "214.39"),
    (3, 1, False, "3.0"),
])
def test_fmt_writes_the_rounded_value_with_fixed_decimals(x, nd, sign, want):
    assert rounding.fmt(x, nd, sign=sign) == want


def test_fmt_takes_numpy_floats():
    np = pytest.importorskip("numpy")
    assert rounding.fmt(np.float64(46.25), 1) == "46.3"
    assert rounding.half_away(np.float64(-0.625), 2) == -0.63


def test_fmt_writes_non_finite_values_as_python_does():
    assert rounding.fmt(float("inf"), 1) == "inf"
    assert rounding.fmt(float("nan"), 1) == "nan"


def test_the_table_and_figure_scripts_round_only_through_the_helper():
    """Every number the paper's tables and figures show goes through rounding.py: no format spec rounds a float there,
    no second copy of the rule, and round() only in Figure 2's gate check (a comparison, never shown)."""
    import re
    code = Path(__file__).resolve().parents[1] / "research_v2"
    for name in ("paper_tables.py", "paper_figs.py"):
        src = (code / name).read_text()
        assert not re.findall(r"\{[^{}]*:[+ ]?\d*\.\d+[f%]\}", src), name
        assert "ROUND_HALF_UP" not in src, name
        rounds = [line for line in src.splitlines() if re.search(r"(?<![\w.])round\(", line)]
        assert all(">= -100 * tol" in line for line in rounds), (name, rounds)
