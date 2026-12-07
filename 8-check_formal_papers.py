#!/usr/bin/env python3
"""Check the Lean citations in formal-papers.md against the live repository.

For every module listed in CITATIONS this verifies:
  1. the file still exists on the default branch of google-deepmind/formal-papers;
  2. every declaration we cite is declared in that file;
  3. the file contains no `sorry` and no `megatheorem` axiom, so nothing we
     rely on is unproved or backed by a private axiom.

It does not check that the statement means what we say it means. That is a
reading job, and each entry in formal-papers.md carries its own limit line.

Needs network access. Exit code 0 when everything resolves, 1 otherwise.

Usage:
    python3 check_formal_papers.py [--quiet]
"""

from __future__ import annotations

import re
import sys
import urllib.error
import urllib.request

REPO = "google-deepmind/formal-papers"
BRANCH = "main"
RAW = f"https://raw.githubusercontent.com/{REPO}/{BRANCH}/"

# module path -> declarations cited in formal-papers.md
CITATIONS: dict[str, list[str]] = {
    "PaperLib/Statistics/Spatial/KrigingVariogramBLUP/IntrinsicVariogramKriging.lean": [
        "IsConditionallyNegDefVariogram",
        "centeredGramKernel",
        "schoenberg_cnd_iff_expNegGaussian_pd",
        "simpleKriging_uniqueBLUP_schurVariance",
        "ordinaryKriging_lagrangeUnbiased_blup",
    ],
    "PaperLib/Statistics/Spatial/VariogramKriging/SchoenbergVariogramKriging.lean": [
        "gaussianSemivariogram",
        "exponentialSemivariogram",
        "powerSemivariogram",
        "maternSemivariogram",
        "nuggetSemivariogram",
        "schoenberg_cnd_iff_exp_posDef",
        "ordinaryKriging_kkt_eq",
        "ordinaryKriging_isBLUE_exactInterpolant",
        "simpleKriging_isBLP",
    ],
    "PaperLib/Statistics/Bayesian/OrdinaryKriging.lean": [
        "simpleKrigingMean",
        "simpleKrigingVar",
        "ordinaryKrigingMean",
        "ordinaryKrigingVarMLE",
        "constMeanMvnPDF_le_ordinaryKriging",
        "simpleKrigingMean_col_eq",
    ],
    "PaperLib/Statistics/Bayesian/GaussianKriging.lean": [
        "ardGaussianCov",
        "ardGaussianCorr",
        "ardGaussianMatrix",
        "ardSimpleKriging",
        "ardOrdinaryKriging",
    ],
    "PaperLib/NumericalAnalysis/ScatteredData/MicchelliNonsingular.lean": [
        "isUnit_multiquadricNodalMatrix",
        "existsUnique_multiquadricNodalCoeffs",
        "multiquadricInterpolant_apply_node",
        "isStrictlyCPD_neg_multiquadric",
    ],
    "PaperLib/NumericalAnalysis/Interpolation/RadialKernel/WendlandC2.lean": [
        "wendlandC2Kernel",
        "isStrictlyPosDefKernel_wendlandC2Kernel",
        "posDef_kernelMatrix_wendlandC2Kernel",
        "contDiff_wendlandC2Kernel",
    ],
    "PaperLib/NumericalAnalysis/ScatteredData/PowerFunctionBound.lean": [
        "exists_powerFunction_le_fillDistance_rpow_uniform",
        "exists_powerFunction_le_fillDistance_rpow",
        "exists_powerFunction_le_fillDistance_pow",
    ],
    "PaperLib/NumericalAnalysis/ScatteredData/DerivativeErrorBound.lean": [
        "exists_fderivWithin_norm_sub_le_fillDistance",
        "exists_multiDerivWithin_sub_le_fillDistance",
        "exists_multiDerivWithin_sub_le_fillDistance_gaussian",
    ],
    "PaperLib/NumericalAnalysis/Approximation/PolyharmonicSpline/ThinPlateError.lean": [
        "beppoLeviSeminorm_sub_tps_le",
        "beppoLeviSeminormSq_eq_add_sub_tps",
        "tps_triangle_error_bound",
        "tps_triangle_error_bound_of_continuous",
    ],
    "PaperLib/NumericalAnalysis/Interpolation/MovingKriging.lean": [
        "isUnit_rpiSaddleMatrix_of_isStrictlyCPD",
        "isUnit_rpiSaddleMatrix_iff_isUnit_krigingGram",
        "sum_rpiShapeVec_eq_one",
        "rpiShapeVec",
    ],
}

DECL_KEYWORDS = (
    "theorem",
    "lemma",
    "def",
    "abbrev",
    "structure",
    "inductive",
    "class",
    "instance",
    "opaque",
)


def fetch(path: str) -> str:
    url = RAW + path
    req = urllib.request.Request(url, headers={"User-Agent": "geo-tools-formal-papers-check"})
    with urllib.request.urlopen(req, timeout=45) as resp:
        return resp.read().decode("utf-8")


def strip_comments(src: str) -> str:
    """Drop Lean comments so words in docstrings do not count as code."""
    out = []
    i = 0
    n = len(src)
    while i < n:
        if src.startswith("/-", i):
            depth = 1
            i += 2
            while i < n and depth:
                if src.startswith("/-", i):
                    depth += 1
                    i += 2
                elif src.startswith("-/", i):
                    depth -= 1
                    i += 2
                else:
                    i += 1
        elif src.startswith("--", i):
            while i < n and src[i] != "\n":
                i += 1
        else:
            out.append(src[i])
            i += 1
    return "".join(out)


def has_declaration(code: str, name: str) -> bool:
    pattern = (
        r"(?m)^\s*(?:@\[[^\]]*\]\s*)*"
        r"(?:(?:private|protected|noncomputable|partial|unsafe|scoped)\s+)*"
        r"(?:" + "|".join(DECL_KEYWORDS) + r")\s+"
        + re.escape(name)
        + r"\b"
    )
    return re.search(pattern, code) is not None


def main() -> int:
    quiet = "--quiet" in sys.argv
    failures: list[str] = []
    total_decls = 0

    for path, decls in CITATIONS.items():
        short = path.rsplit("/", 1)[-1]
        try:
            src = fetch(path)
        except urllib.error.HTTPError as exc:
            failures.append(f"{path}: HTTP {exc.code}")
            print(f"FAIL  {short:<42} missing upstream ({path})")
            continue
        except Exception as exc:  # network, timeout, decode
            failures.append(f"{path}: {exc}")
            print(f"FAIL  {short:<42} could not fetch ({exc})")
            continue

        code = strip_comments(src)
        problems: list[str] = []

        if re.search(r"\bsorry\b", code):
            problems.append("contains sorry")
        if "megatheorem" in code:
            problems.append("depends on a megatheorem axiom")

        missing = [d for d in decls if not has_declaration(code, d)]
        for name in missing:
            problems.append(f"missing declaration {name}")

        total_decls += len(decls)
        if problems:
            failures.append(f"{path}: " + "; ".join(problems))
            print(f"FAIL  {short:<42} " + "; ".join(problems))
        elif not quiet:
            print(f"ok    {short:<42} {len(decls)} declarations, no sorry, no megatheorem")

    print()
    if failures:
        print(f"{len(failures)} of {len(CITATIONS)} modules failed, {total_decls} declarations checked")
        return 1
    print(
        f"All {len(CITATIONS)} modules resolve on {REPO}@{BRANCH}, "
        f"{total_decls} declarations present, no sorry, no megatheorem."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
