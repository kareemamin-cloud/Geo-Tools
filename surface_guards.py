#!/usr/bin/env python3
"""Gate a surface delivery: five numeric checks on the contact points behind it.

Run this before any surface leaves the program. It does not look at the code and it
does not look at a picture. It takes the points the surface was fitted to and measures
what the fit does between and outside them.

The five checks, in this order:

  1  reproduce      the surface must pass through its own points (max error, m)
  2  crossings      where this surface drops below the next one down (%, and m)
  3  overshoot      how far the surface goes above/below the data z range (m, %)
  4  TV             how much the surface wiggles against a linear interpolant of
                    the same points on the same grid (ratio)
  5  drop-one       how far the whole surface moves when one point is removed
                    (median and max, % of the data z range)

Not a check: the condition number. On the six Castle Hill surfaces (7 Dec 2026) the
solver reported cond 4e22-8e23 on map coordinates and the answer was still exact:
shifting the origin moved the surface by less than 0.005 m, scaling the coordinates
by 3000 changed nothing, and the fit reproduced its own points to 0.000 m. A gate on
cond would reject good surfaces and accept inverted ones. A gate on reproduction
does the job cond is usually asked to do.

Measured on those six real surfaces (Castle Hill, 68 contacts, 5-15 per surface):
reproduction 0.000 m; overshoot 0-66.9 m above and 3.2-72.9 m below the data range
(0-20% of it); TV ratio 0.85-1.29; drop-one median 9.4-35.2% and max 33.3-76.9% of
the data range, with up to 288 m of movement more than 500 m away; crossings between
adjacent surfaces 0-32.8% of the cells. The point sets are not coplanar
(sigma1/sigma3 = 17.3-76.7, RMS distance to the best plane 14.8-95.6 m); what makes
them sensitive is that there are 5-15 of them over 3-6 km, not that they lie flat.
Overshoot, TV and drop-one are measured inside the convex hull of the points only:
outside it every interpolant extrapolates, and a tilted plane would score as
overshoot at the corners of its own bounding box.

The limits below are criteria, not measurements. They are not taken from Castle Hill,
because a gate tuned to the surfaces we already have can never fail: it would only
answer "am I still as bad as I was". Four of them are definitional or geometric:

  crossings        0% of cells. Two units that cross each other are wrong, there is no
                   acceptable partial crossing.
  overshoot        5% of the data z range, above or below. A surface that leaves the
                   range the data supports by more than a twentieth of it is not a
                   reading of the data any more.
  reproduction     1e-6 m. The surface is an interpolant; if it does not pass through
                   its own points the solve is broken, not the geology.
  TV               1.25 x the TV of a linear interpolant of the same points. This one
                   is an opinion: it says a surface should not wiggle much more than
                   the data itself does, and the number is a choice, not a law.

Drop-one sensitivity is reported, not judged: how far the surface moves when a point
is removed depends on how many points there are and how far apart they sit, and that
is a property of the data, not a defect of the surface.

Input: a CSV with surface,x,y,z columns (header names are matched loosely) or a JSON
{"surfaces": {"name": [[x, y, z], ...]}}. Surfaces are checked in the order given by
--order, or in the order they appear in the file.

    python3 surface_guards.py points.csv
    python3 surface_guards.py points.csv --order "Q base,Enys,Coleridge,Amuri"
    python3 surface_guards.py --self-test

Needs numpy and scipy. Exit code 0 when every check passes, 1 otherwise.
"""

from __future__ import annotations

import argparse
import csv
import json
import sys

import numpy as np
from scipy.spatial import Delaunay

# ---------------------------------------------------------------- limits
# worst measured on the six Castle Hill contact surfaces, 2026-12-07
LIMITS = {
    "repro_abs": 1e-6,      # m, absolute: the surface must pass through its points
    "cross_pct": 0.0,       # % of cells where this surface is below the next one
    "over_rel": 0.05,       # of the data z range, above
    "under_rel": 0.05,      # of the data z range, below
    "tv_ratio": 1.25,       # surface TV / linear-interpolant TV (opinion, see above)
}
# reported, not judged: how far the surface moves when one point is removed
DROP_ONE_REPORTED_ONLY = True
VERSION = "2"
GRID = 81          # cells per side for the surface sweep
FAR_FIELD = 500.0  # metres from the removed point that counts as "far away"


# ---------------------------------------------------------------- fitting
def fit_tps(P):
    """Thin-plate spline r^2 log r with affine terms, through (x, y, z)."""
    xy = P[:, :2]
    origin = xy.mean(0)
    X, Y = xy[:, 0] - origin[0], xy[:, 1] - origin[1]
    n = len(P)
    r = np.hypot(X[:, None] - X[None, :], Y[:, None] - Y[None, :])
    with np.errstate(divide="ignore", invalid="ignore"):
        K = np.where(r > 0, r * r * np.log(r), 0.0)
    A = np.zeros((n + 3, n + 3))
    A[:n, :n] = K
    A[:n, n], A[:n, n + 1], A[:n, n + 2] = 1.0, X, Y
    A[n, :n], A[n + 1, :n], A[n + 2, :n] = 1.0, X, Y
    w = np.linalg.solve(A, np.concatenate([P[:, 2], [0.0, 0.0, 0.0]]))

    def surface(mx, my):
        qx = np.atleast_1d(np.asarray(mx, float)) - origin[0]
        qy = np.atleast_1d(np.asarray(my, float)) - origin[1]
        r2 = np.hypot(qx[:, None] - X[None, :], qy[:, None] - Y[None, :])
        with np.errstate(divide="ignore", invalid="ignore"):
            K2 = np.where(r2 > 0, r2 * r2 * np.log(r2), 0.0)
        return K2 @ w[:n] + w[n] + w[n + 1] * qx + w[n + 2] * qy

    return surface


def sweep(P, n=GRID):
    """Surface values on an n x n grid over the points' own bounding box."""
    gx = np.linspace(P[:, 0].min(), P[:, 0].max(), n)
    gy = np.linspace(P[:, 1].min(), P[:, 1].max(), n)
    GX, GY = np.meshgrid(gx, gy)
    return GX, GY, fit_tps(P)(GX.ravel(), GY.ravel()).reshape(GX.shape)


def linear_on(P, GX, GY):
    """Linear interpolant of the same points on the same grid (nan outside the hull)."""
    tri = Delaunay(P[:, :2])
    q = np.c_[GX.ravel(), GY.ravel()]
    simp = tri.find_simplex(q)
    out = np.full(len(q), np.nan)
    inside = simp >= 0
    if inside.any():
        T = tri.transform[simp[inside]]
        d = q[inside] - T[:, 2, :]
        bc = np.einsum("ijk,ik->ij", T[:, :2, :], d)
        bc = np.c_[bc, 1 - bc.sum(1)]
        out[inside] = np.einsum("ij,ij->i", bc, P[tri.simplices[simp[inside]], 2])
    return out.reshape(GX.shape)


def total_variation(Z):
    a = np.abs(np.diff(Z, axis=1)); a = a[np.isfinite(a)]
    b = np.abs(np.diff(Z, axis=0)); b = b[np.isfinite(b)]
    return float(a.sum() + b.sum())


# ---------------------------------------------------------------- the five checks
def check_surface(P, below=None, limits=LIMITS):
    """All five checks for one surface. P is (x, y, z); below is the next surface down."""
    n = len(P)
    z = P[:, 2]
    zr = float(z.max() - z.min()) or 1.0
    surf = fit_tps(P)
    GX, GY, Z = sweep(P)

    # 1 reproduce
    repro = float(np.max(np.abs(surf(P[:, 0], P[:, 1]) - z)))

    # Inside the convex hull only: outside it every interpolant extrapolates, and a
    # tilted plane would score as "overshoot" at the corners of its own bounding box.
    Zl = linear_on(P, GX, GY)
    hull = np.isfinite(Zl)
    Zin = np.where(hull, Z, np.nan)

    # 3 overshoot: how far the surface leaves the data range where the data surrounds it
    zin = Zin[np.isfinite(Zin)]
    over = max(0.0, float(zin.max() - z.max())) if zin.size else 0.0
    under = max(0.0, float(z.min() - zin.min())) if zin.size else 0.0

    # 4 TV against a linear interpolant of the same points, over the same cells
    tv_ratio = (total_variation(Zin) / total_variation(Zl)) if total_variation(Zl) > 0 else float("nan")

    # 5 drop one point
    moves, far = [], []
    for i in range(n):
        keep = np.ones(n, bool); keep[i] = False
        if keep.sum() < 3:
            continue
        d = np.abs(fit_tps(P[keep])(GX.ravel(), GY.ravel()).reshape(GX.shape) - Z)
        moves.append(float(np.nanmax(d[hull])) if hull.any() else float("nan"))
        dist = np.hypot(GX - P[i, 0], GY - P[i, 1])
        if (dist > FAR_FIELD).any():
            far.append(float(np.nanmax(d[dist > FAR_FIELD])))
    drop_med = float(np.median(moves)) if moves else float("nan")
    drop_max = float(np.max(moves)) if moves else float("nan")
    far_max = float(np.max(far)) if far else float("nan")

    # 2 crossings with the surface below, over the window they share.
    # None means "not computed" and is never reported as a pass: either the check does
    # not apply (this is the bottom surface, there is nothing below it) or it could not
    # be run (no common map window, fewer than 3 points below).
    cross_pct = cross_min = None
    if below is None:
        cross_note = "n/a: bottom surface, nothing below it"
    elif len(below) < 3:
        cross_note = f"not computed: {len(below)} points in the surface below"
    else:
        Pb = below
        x0, x1 = max(P[:, 0].min(), Pb[:, 0].min()), min(P[:, 0].max(), Pb[:, 0].max())
        y0, y1 = max(P[:, 1].min(), Pb[:, 1].min()), min(P[:, 1].max(), Pb[:, 1].max())
        if x1 > x0 and y1 > y0:
            gx = np.linspace(x0, x1, 61); gy = np.linspace(y0, y1, 61)
            BX, BY = np.meshgrid(gx, gy)
            Zu = surf(BX.ravel(), BY.ravel()).reshape(BX.shape)
            Zb = fit_tps(Pb)(BX.ravel(), BY.ravel()).reshape(BX.shape)
            gap = Zu - Zb
            cross_pct = 100.0 * float((gap < 0).mean())
            cross_min = float(gap.min())
            cross_note = ""
        else:
            cross_note = "not computed: the two surfaces share no map window"

    checks = {
        "reproduce": repro <= limits["repro_abs"],
        "overshoot": (over <= limits["over_rel"] * zr) and (under <= limits["under_rel"] * zr),
        "tv": (tv_ratio == tv_ratio) and tv_ratio <= limits["tv_ratio"],   # nan never passes
    }
    if cross_pct is None:
        if below is not None:                      # it applies but could not be run
            checks["crossings"] = False
    else:
        checks["crossings"] = cross_pct <= limits["cross_pct"]
    return {
        "n": n, "zrange": zr, "repro": repro, "over": over, "under": under, "hull_pct": 100 * float(hull.mean()),
        "over_pct": 100 * over / zr, "under_pct": 100 * under / zr,
        "tv_ratio": tv_ratio, "drop_med_pct": 100 * drop_med / zr,
        "drop_max_pct": 100 * drop_max / zr, "far_max": far_max,
        "cross_pct": cross_pct, "cross_min": cross_min, "cross_note": cross_note,
        "failed": [k for k, ok in checks.items() if not ok],
    }


# ---------------------------------------------------------------- input
def load_points(path):
    """CSV (surface,x,y,z with loose header matching) or JSON {"surfaces": {name: [[x,y,z]...]}}."""
    if path.lower().endswith(".json"):
        raw = json.load(open(path))
        return {k: np.array(v, float) for k, v in raw["surfaces"].items()}
    with open(path, newline="") as fh:
        rows = list(csv.DictReader(fh))
    if not rows:
        raise SystemExit(f"{path}: no rows")
    keys = {k.lower().strip(): k for k in rows[0]}
    def pick(*names):
        for nm in names:
            if nm in keys:
                return keys[nm]
        raise SystemExit(f"{path}: no column for {names[0]}; columns are {sorted(keys)}")
    ks, kx, ky, kz = pick("surface", "unit", "layer"), pick("x", "easting"), pick("y", "northing"), pick("z", "elevation", "rl")
    out: dict[str, list] = {}
    for r in rows:
        out.setdefault(r[ks].strip(), []).append([float(r[kx]), float(r[ky]), float(r[kz])])
    return {k: np.array(v, float) for k, v in out.items()}


# ---------------------------------------------------------------- report
def report(surfaces, order=None, limits=LIMITS):
    names = order or list(surfaces)
    missing = [n for n in names if n not in surfaces]
    if missing:
        raise SystemExit(f"order names not in the file: {missing}")
    print(f"surface_guards.py v{VERSION} - crossings 0% | overshoot 5% of range | "
          f"reproduction {limits['repro_abs']:g} m | TV {limits['tv_ratio']}x linear | "
          f"drop-one reported only")
    print()
    print(f'{"surface":24s} {"n":>2s} {"repro m":>9s} {"cross %":>7s} {"cross min":>9s} '
          f'{"over m":>7s} {"over %":>6s} {"under m":>7s} {"under %":>7s} {"TV":>5s} '
          f'{"drop med%":>9s} {"drop max%":>9s} {"far m":>6s}  status')
    bad = 0
    for i, name in enumerate(names):
        P = surfaces[name]
        if len(P) < 3:
            print(f'{name[:24]:24s} {len(P):2d}  skipped: fewer than 3 points')
            continue
        below = surfaces[names[i + 1]] if i + 1 < len(names) else None
        r = check_surface(P, below, limits)
        status = "PASS" if not r["failed"] else "FAIL " + ",".join(r["failed"])
        if r["cross_note"].startswith("n/a"):
            status += "  (" + r["cross_note"] + ")"
        elif r["cross_note"]:
            status += "  (" + r["cross_note"] + ")"
        bad += 1 if r["failed"] else 0
        cross = "n/a" if r["cross_pct"] is None else f'{r["cross_pct"]:7.1f}'
        cmin = "  -    " if r["cross_min"] is None else f'{r["cross_min"]:9.1f}'
        print(f'{name[:24]:24s} {r["n"]:2d} {r["repro"]:9.3f} {cross:>7s} {cmin:>9s} '
              f'{r["over"]:7.1f} {r["over_pct"]:6.1f} {r["under"]:7.1f} {r["under_pct"]:7.1f} '
              f'{r["tv_ratio"]:5.2f} {r["drop_med_pct"]:9.1f} {r["drop_max_pct"]:9.1f} {r["far_max"]:6.0f}  {status}')
    print()
    print(f"{bad} of {len(names)} surfaces failed. cond is deliberately not a check: see the header.")
    print(f"EXIT {1 if bad else 0}")
    return 1 if bad else 0


# ---------------------------------------------------------------- self test
def self_test():
    """Cases with an answer we already know, so the gate itself is checked."""
    ok = True
    rng = np.random.default_rng(20261207)
    xy = rng.uniform(0, 1000, size=(12, 2))

    def say(name, got, want, tol):
        nonlocal ok
        good = abs(got - want) <= tol
        ok &= good
        print(f'{"ok  " if good else "FAIL"} {name:34s} got {got:10.4f} want {want:8.4f} +-{tol}')

    # a plane must be reproduced exactly, with no overshoot and no extra wiggle
    z = 100 + 0.01 * xy[:, 0] + 0.02 * xy[:, 1]
    r = check_surface(np.c_[xy, z])
    say("plane: reproduction error m", r["repro"], 0.0, 1e-6)
    say("plane: overshoot above m", r["over"], 0.0, 1e-6)
    say("plane: drop-one movement %", r["drop_med_pct"], 0.0, 1e-6)
    say("plane: TV ratio", r["tv_ratio"], 1.0, 1e-6)

    # one spike in an otherwise flat sheet: removing it must move the surface a lot
    z2 = np.full(12, 100.0); z2[0] = 300.0
    r2 = check_surface(np.c_[xy, z2])
    assert r2["drop_max_pct"] > 50, r2
    print(f'{"ok  " if r2["drop_max_pct"] > 50 else "FAIL"} spike: drop-one max %          got {r2["drop_max_pct"]:10.1f} want >50')

    # a surface that dips below the next one down must be reported as crossing
    top = np.c_[xy, np.full(12, 200.0)]
    low = np.c_[xy + 1.0, np.full(12, 150.0) + 100 * (xy[:, 0] > 500)]
    r3 = check_surface(top, below=low)
    assert r3["cross_pct"] > 0, r3
    print(f'{"ok  " if r3["cross_pct"] > 0 else "FAIL"} crossing: cells crossed %        got {r3["cross_pct"]:10.1f} want >0')

    # The gate's own exit code: a point set that must fail has to come back with 1.
    # Without this, a broken exit path is invisible until something ships on it.
    import os, subprocess, tempfile

    def run_cli(rows):
        with tempfile.NamedTemporaryFile("w", suffix=".csv", delete=False, newline="") as fh:
            fh.write("surface,x,y,z\n")
            for r in rows:
                fh.write(",".join(str(v) for v in r) + "\n")
            path = fh.name
        try:
            p = subprocess.run([sys.executable, __file__, path], capture_output=True, text=True)
            return p.returncode, p.stdout + p.stderr
        finally:
            os.unlink(path)

    crossing = [("A", float(x), float(y), 200.0) for x, y in xy] + \
               [("B", float(x) + 1.0, float(y), 150.0 + 100 * (x > 500)) for x, y in xy]
    rc, out = run_cli(crossing)
    good = rc == 1 and "FAIL" in out
    ok &= good
    print(f'{"ok  " if good else "FAIL"} failing set: exit code            got {rc:10d} want        1')

    clean = [("A", float(x), float(y), 200.0) for x, y in xy] + \
            [("B", float(x) + 1.0, float(y), 100.0) for x, y in xy]
    rc2, out2 = run_cli(clean)
    good2 = rc2 == 0 and "FAIL" not in out2
    ok &= good2
    print(f'{"ok  " if good2 else "FAIL"} clean set: exit code              got {rc2:10d} want        0')

    good3 = "n/a" in out2 and "nan" not in out2.lower()
    ok &= good3
    print(f'{"ok  " if good3 else "FAIL"} bottom surface reported             got {"n/a" if "n/a" in out2 else "something else":>10s} want      n/a, no nan')

    # a check that cannot be run must fail the gate, not pass it silently
    apart = [("A", float(x), float(y), 200.0) for x, y in xy] + \
            [("B", float(x) + 50000.0, float(y), 100.0) for x, y in xy]
    rc4, out4 = run_cli(apart)
    good4 = rc4 == 1 and "not computed" in out4
    ok &= good4
    print(f'{"ok  " if good4 else "FAIL"} no common window: exit code      got {rc4:10d} want        1')

    print()
    print("self-test passed" if ok else "self-test FAILED")
    return 0 if ok else 1


def main() -> int:
    ap = argparse.ArgumentParser(description="Gate a surface delivery on five numeric checks.")
    ap.add_argument("points", nargs="?", help="CSV or JSON of surface,x,y,z")
    ap.add_argument("--order", help="comma-separated surface names, top first")
    ap.add_argument("--self-test", action="store_true")
    a = ap.parse_args()
    if a.self_test:
        return self_test()
    if not a.points:
        ap.error("give a points file or --self-test")
    surfaces = load_points(a.points)
    order = [s.strip() for s in a.order.split(",")] if a.order else None
    return report(surfaces, order)


if __name__ == "__main__":
    sys.exit(main())
