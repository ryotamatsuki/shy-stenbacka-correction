"""Independent C7/C8 regression, using rational piecewise-affine composition.

For each tested parameter triple, locate *all* fixed points of B composed
with itself by partitioning at every possible change of affine formula.
This finite test is supplementary to the general analytic argument.
"""
from fractions import Fraction as Q
from itertools import combinations, pairwise


def check(r, d, cap):
    zero = Q(0)
    slope = 2 / (9 * r - 4)
    mono = d / (4 * r - 1)
    # Under strict concavity the maximum is at a stationary action, a
    # rival-exit kink or an endpoint. At own entry the derivative is
    # nonpositive. Compare the active optimum with the kink, then the
    # monopoly optimum with the kink.
    def B(z):
        kink = d + 2 * z
        active = slope * (d - z)
        optimum = active if active <= kink else max(kink, mono)
        return min(cap, max(zero, optimum))

    lines = [(zero, zero), (zero, cap), (zero, mono), (Q(2), d),
             (-slope, slope * d)]
    cut = {zero, cap}
    for (a, b), (c, e) in combinations(lines, 2):
        if a != c and 0 < (e - b) / (a - c) < cap:
            cut.add((e - b) / (a - c))
    rising = any(B(v) > B(u) for u, v in pairwise(sorted(cut)))
    assert rising == (r < Q(2, 3) and cap > max(d, mono))
    grid = set(cut)
    for a, b in lines:
        if a:
            grid.update((x - b) / a for x in cut if 0 < (x - b) / a < cap)

    def gap(z):
        return B(B(z)) - z

    # The gap is affine between successive grid points, including the
    # endpoints by continuity. Recover both isolated roots and intervals.
    roots = {z for z in grid if gap(z) == 0}
    intervals = []
    for u, v in pairwise(sorted(grid)):
        lo, hi = gap(u), gap(v)
        if lo == hi == 0:
            intervals.append((u, v))
        elif lo * hi < 0:
            roots.add(u - lo * (v - u) / (hi - lo))
    s = 2 * d / (9 * r - 2)
    if r == Q(2, 3) and cap > d / 2:
        left, right = max(zero, d - cap), min(d, cap)
        assert min(roots) == left and max(roots) == right
        assert sum(v - u for u, v in intervals) == right - left
        assert all(B(z) == d - z for z in roots)
    else:
        assert not intervals
        t = min(s, cap)
        expected = {(t, t)}
        if r < Q(2, 3) and cap > s:
            h = min(cap, max(d, mono))
            l = max(zero, slope * (d - h))
            expected.update({(l, h), (h, l)})
        assert {(z, B(z)) for z in roots} == expected


if __name__ == "__main__":
    count = 0
    for rho in (Q(445, 1000), Q(17, 36), Q(1, 2), Q(3, 5),
                Q(665, 1000), Q(2, 3), Q(667, 1000), Q(3, 4), Q(2)):
        for delta in (Q(1, 3), Q(1), Q(7, 5)):
            for threshold in {delta / 2, 2 * delta / (9 * rho - 2), delta,
                              delta / (4 * rho - 1)}:
                for factor in (Q(1, 8), Q(999, 1000), Q(1), Q(1001, 1000), Q(3)):
                    check(rho, delta, threshold * factor)
                    count += 1
    print(f"Completed {count} exact C7/C8 checks")
