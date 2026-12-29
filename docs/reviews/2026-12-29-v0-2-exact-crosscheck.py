#!/usr/bin/env python3
"""Documentation-only exact-arithmetic cross-check for SPLY spec v0.2.

This is an experiment/reference oracle, not production SPLY code.
It compares two distinct exact formulations:
1. a full rational Vandermonde linear-system solve (Gaussian elimination);
2. Newton divided differences on the first d+1 distinct points, followed by
   exact evaluation at every remaining distinct point.
"""
from fractions import Fraction
from itertools import permutations
import random


def gaussian_solve(points, degree):
    """Return (status, coefficients) for all equations over Q."""
    width = degree + 1
    matrix = [
        [Fraction(x) ** j for j in range(width)] + [Fraction(y)]
        for x, y in points
    ]
    row = 0
    pivots = []
    for col in range(width):
        pivot = next(
            (i for i in range(row, len(matrix)) if matrix[i][col] != 0),
            None,
        )
        if pivot is None:
            continue
        matrix[row], matrix[pivot] = matrix[pivot], matrix[row]
        scale = matrix[row][col]
        matrix[row] = [value / scale for value in matrix[row]]
        for i in range(len(matrix)):
            if i != row and matrix[i][col] != 0:
                scale = matrix[i][col]
                matrix[i] = [
                    matrix[i][j] - scale * matrix[row][j]
                    for j in range(width + 1)
                ]
        pivots.append(col)
        row += 1

    for values in matrix:
        if all(values[col] == 0 for col in range(width)) and values[width] != 0:
            return "DEGREE_VIOLATION", None
    if len(pivots) < width:
        return "TWO_SOLUTIONS", None

    coefficients = [Fraction(0)] * width
    for i, col in enumerate(pivots):
        coefficients[col] = matrix[i][width]
    return "RECOVERED", tuple(coefficients)


def newton_coefficients(points):
    """Interpolate all supplied distinct points; return monomial coefficients."""
    xs = [Fraction(x) for x, _ in points]
    table = [Fraction(y) for _, y in points]
    divided = []
    for order in range(len(points)):
        divided.append(table[0])
        table = [
            (table[i + 1] - table[i]) / (xs[i + order + 1] - xs[i])
            for i in range(len(table) - 1)
        ]

    polynomial = [divided[-1]]
    for index in range(len(points) - 2, -1, -1):
        expanded = [Fraction(0)] * (len(polynomial) + 1)
        for power, coefficient in enumerate(polynomial):
            expanded[power] -= xs[index] * coefficient
            expanded[power + 1] += coefficient
        expanded[0] += divided[index]
        polynomial = expanded
    return tuple(polynomial)


def evaluate(coefficients, x):
    x = Fraction(x)
    return sum(
        coefficient * x**power
        for power, coefficient in enumerate(coefficients)
    )


def normalize_and_check_conflicts(points):
    """Keep first occurrence of each x; return conflict flag and unique rows."""
    first_y = {}
    unique = []
    for x, y in points:
        x, y = Fraction(x), Fraction(y)
        if x in first_y:
            if first_y[x] != y:
                return True, unique
        else:
            first_y[x] = y
            unique.append((x, y))
    return False, unique


def classify_gaussian(points, degree):
    conflict, unique = normalize_and_check_conflicts(points)
    if conflict:
        return "CONFLICT", None
    if len(unique) < degree + 1:
        return "TWO_SOLUTIONS", None
    return gaussian_solve(unique, degree)


def classify_newton(points, degree):
    conflict, unique = normalize_and_check_conflicts(points)
    if conflict:
        return "CONFLICT", None
    if len(unique) < degree + 1:
        return "TWO_SOLUTIONS", None
    basis = unique[: degree + 1]
    coefficients = newton_coefficients(basis)
    if any(
        evaluate(coefficients, x) != y
        for x, y in unique[degree + 1 :]
    ):
        return "DEGREE_VIOLATION", None
    return "RECOVERED", coefficients


def run():
    fixtures = [
        ("empty_degree_zero", [], 0, "TWO_SOLUTIONS"),
        ("constant_degree_zero", [(0, 7), (2, 7), (-3, 7)], 0, "RECOVERED"),
        ("exactly_d_plus_1", [(0, 3), (1, -2), (2, 5)], 2, "RECOVERED"),
        ("consistent_excess_points", [(-2, 7), (-1, 2), (0, 1), (1, 4), (2, 11)], 2, "RECOVERED"),
        ("same_x_conflict", [(0, 1), (0, 2), (1, 4)], 1, "CONFLICT"),
        ("multiple_conflict_groups", [(0, 1), (0, 2), (1, 3), (1, 9)], 1, "CONFLICT"),
        ("hidden_degree_d_plus_1_points", [(0, 0), (1, 1), (2, 4)], 2, "RECOVERED"),
        ("hidden_degree_consistent_excess", [(0, 0), (1, 1), (2, 4), (3, 9)], 2, "RECOVERED"),
        ("hidden_degree_inconsistent_excess", [(0, 0), (1, 1), (2, 4), (3, 10)], 2, "DEGREE_VIOLATION"),
        ("negative_fractional", [(-1, Fraction(1, 2)), (0, Fraction(1, 3)), (1, Fraction(1, 2))], 2, "RECOVERED"),
    ]
    for name, points, degree, expected in fixtures:
        left = classify_gaussian(points, degree)
        right = classify_newton(points, degree)
        assert left == right, (name, left, right)
        assert left[0] == expected, (name, left, expected)
        if left[1] is not None:
            assert len(left[1]) == degree + 1
        print(f"FIXTURE {name}: {left[0]} PASS")

    # 120 input permutations: mathematical result must remain invariant.
    base = [(-2, 7), (-1, 2), (0, 1), (1, 4), (2, 11)]
    permutation_results = {
        classify_newton(list(order), 2)
        for order in permutations(base)
    }
    assert len(permutation_results) == 1
    print("PERMUTATIONS 120: invariant classification and coefficients PASS")

    # Exact integer arithmetic above the IEEE-754 exact-integer boundary.
    large = 2**53 + 123
    large_points = [(large, 2 * large + 1), (large + 1, 2 * (large + 1) + 1)]
    assert classify_gaussian(large_points, 1) == ("RECOVERED", (Fraction(1), Fraction(2)))
    assert classify_newton(large_points, 1) == ("RECOVERED", (Fraction(1), Fraction(2)))
    print("LARGE_INTEGER >2^53: exact coefficients PASS")

    # Deterministic differential sample; rational coordinates include repeats.
    rng = random.Random(20261229)
    counts = {}
    for case_number in range(5000):
        degree = rng.randint(0, 4)
        count = rng.randint(0, 9)
        points = [
            (
                Fraction(rng.randint(-5, 5), rng.randint(1, 5)),
                Fraction(rng.randint(-20, 20), rng.randint(1, 7)),
            )
            for _ in range(count)
        ]
        left = classify_gaussian(points, degree)
        right = classify_newton(points, degree)
        assert left == right, (case_number, degree, points, left, right)
        counts[left[0]] = counts.get(left[0], 0) + 1
    print(f"RANDOM_CASES 5000: 0 mismatches; counts={counts}")
    print("RESULT: ALL CHECKS PASSED")


if __name__ == "__main__":
    run()
