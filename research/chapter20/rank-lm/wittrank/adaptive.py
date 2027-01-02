"""Allocate equal-width blocks using measured per-module loss penalties."""

from collections.abc import Mapping
from fractions import Fraction
from math import isfinite
from operator import index


def _positive_integer(value, name):
    try:
        n = index(value)
    except TypeError as exc:
        raise ValueError(f"{name} must be a positive integer") from exc
    if isinstance(value, bool) or n < 1:
        raise ValueError(f"{name} must be a positive integer")
    return n


def _penalty(value):
    if isinstance(value, (bool, str, bytes, complex)):
        raise ValueError("penalties must be finite real numbers")
    try:
        score = float(value)
    except (TypeError, ValueError, OverflowError) as exc:
        raise ValueError("penalties must be finite real numbers") from exc
    if not isfinite(score):
        raise ValueError("penalties must be finite real numbers")
    # Preserve exact sums of the measured floats, including negative deltas.
    return Fraction.from_float(score)


def choose(scores, width, reference=4, exact=True):
    """Minimize total estimated loss under a common base-parameter budget.

    Each row of scores is a mapping from candidate group count g to the
    measured validation loss penalty for that module. Each g must divide
    width. A module costs 4 * width**2 / g parameters. Shared basis and
    low-rank terms must cost the same across the options for this budget
    to compare total model sizes.

    The budget equals using reference groups everywhere. With exact=False
    an underspend is allowed. Ties favor the fewest changes from the uniform
    reference, then the lexicographically smallest tuple in module order.
    Raises ValueError when no feasible tuple exists. The optimization is
    exact for the additive estimates, which omit cross-module interactions.
    """
    width = _positive_integer(width, "width")
    reference = _positive_integer(reference, "reference")
    if width % reference:
        raise ValueError("reference must divide width")
    if not isinstance(exact, bool):
        raise ValueError("exact must be boolean")
    rows = tuple(scores)
    if not rows:
        raise ValueError("provide at least one module")
    full = 4 * width**2
    budget = len(rows) * (full // reference)

    # For a fixed spend the best prefix dominates all other prefixes,
    # since any remaining suffix is available to each of them.
    states = {0: (Fraction(0), 0, ())}
    for row in rows:
        if not isinstance(row, Mapping) or not row:
            raise ValueError("each module needs a nonempty score mapping")
        options = []
        for groups, value in row.items():
            g = _positive_integer(groups, "groups")
            if width % g:
                raise ValueError("each group count must divide width")
            options.append((g, full // g, _penalty(value)))

        next_states = {}
        for spent, (loss, changes, path) in states.items():
            for g, cost, delta in options:
                total = spent + cost
                if total > budget:
                    continue
                candidate = (loss + delta, changes + (g != reference), path + (g,))
                if total not in next_states or candidate < next_states[total]:
                    next_states[total] = candidate
        states = next_states

    if not states or (exact and budget not in states):
        raise ValueError("no group allocation satisfies the parameter budget")
    winner = states[budget] if exact else min(states.values())
    return winner[2]
