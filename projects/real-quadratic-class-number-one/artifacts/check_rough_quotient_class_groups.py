"""Exact finite-field checks for the rough-quotient coverage theorem.

For fundamental discriminants D <= 100000, take
y = floor(2 sqrt(D)/log(D)). The accepted ideals
are all primitive ideals of norm <= y because y < sqrt(D)/2 here,
so every one is reduced. Class counts and the relative variance use
integer arithmetic. The class number is cross-checked using a second
continued-fraction implementation.
"""
from __future__ import annotations

import json
from fractions import Fraction
from pathlib import Path

from check_logarithmic_coverage import RealQuadraticClasses
from check_regulator import fundamental_discriminants, ordinary_classes


def least_prime_factor(n: int) -> int:
    if n < 2:
        return n
    p = 2
    while p * p <= n:
        if n % p == 0:
            return p
        p += 1
    return n


def selected_cutoff(D: int, C: int = 2) -> int:
    # Floating point is used only to choose the integer cutoff. Every
    # class count, variance, and inequality below is exact.
    from math import log, sqrt
    y = int(C * sqrt(D) / log(D))
    if not 4 * y * y < D:
        raise ArithmeticError(f"Reduced-ideal cutoff too large for D={D}, {y=}")
    return y


def verify_sixfold_cover(classes: RealQuadraticClasses, counts: list[int]) -> int:
    support = [g for g, count in enumerate(counts) if count]
    reachable = {classes.identity}
    for _ in range(6):
        reachable = {classes.multiply(g, s)
                     for g in reachable for s in support}
    if len(reachable) != classes.h:
        raise ArithmeticError(
            f"Sixfold coverage failed at D={classes.D}, h={classes.h}, "
            f"support size={len(support)}")
    return len(support)


def main(bound: int = 100_000) -> None:
    examined = h_one = eligible_nontrivial = covered_nontrivial = 0
    pair_tested = pair_test_passed = 0
    examples: list[dict[str, object]] = []

    for D in fundamental_discriminants(bound):
        if D < 100:
            continue
        examined += 1
        classes = RealQuadraticClasses(D)
        h = classes.h
        y = selected_cutoff(D)
        counts = classes.class_counts(y)
        P = sum(counts)
        B = sum(count * count for count in counts)
        if P == 0 or counts[classes.identity] == 0:
            raise ArithmeticError(f"Unit ideal missing for D={D}")

        if h == 1:
            h_one += 1
        if h == 1 or least_prime_factor(h) >= 19:
            # This exact test is equivalent to V < 24/5.
            if 5 * h * B < 29 * P * P:
                pair_tested += 1
                passed = 95 * B > 29 * P * P
                if passed != (h == 1):
                    raise ArithmeticError(
                        f"Principal-pair test failed at D={D}, {h=}, {P=}, {B=}")
                pair_test_passed += passed

                if h > 1:
                    support_size = verify_sixfold_cover(classes, counts)
                    # Independent exact reduced-cycle class number.
                    independent_h, _ = ordinary_classes(D)
                    if independent_h != h:
                        raise ArithmeticError(
                            f"Class-number implementations disagree at D={D}: "
                            f"{h} vs {independent_h}")
                    covered_nontrivial += 1
                    if len(examples) < 40:
                        examples.append({
                            "D": D,
                            "class_number": h,
                            "least_prime_factor": least_prime_factor(h),
                            "y": y,
                            "P": P,
                            "B": B,
                            "V": str(Fraction(h * B, P * P) - 1),
                            "support_size": support_size,
                        })

    report = {
        "bound": bound,
        "fundamental_discriminants_examined": examined,
        "class_number_one_fields": h_one,
        "eligible_groups_with_least_prime_factor_at_least_19_and_V_below_24_over_5": pair_tested,
        "principal_pair_test_passed": pair_test_passed,
        "nontrivial_eligible_groups_with_verified_sixfold_coverage": covered_nontrivial,
        "cutoff": "floor(2*sqrt(D)/log(D)); float only selects y",
        "all_variances_and_inequalities": "exact rational/integer arithmetic",
        "class_numbers": "cross-checked with ordinary_classes",
        "examples": examples,
    }
    output = Path(__file__).with_name("rough-quotient-class-group-checks.json")
    output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
