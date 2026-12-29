#!/usr/bin/env python3
"""Stress observations for exact rational interpolation; not production code."""
from fractions import Fraction
import gc
import random
import statistics
import time
import tracemalloc


def bits(value):
    return max(abs(value.numerator).bit_length(), value.denominator.bit_length())


def newton(points):
    xs = [x for x, _ in points]
    differences = [y for _, y in points]
    divided = []
    maximum = max((bits(v) for v in xs + differences), default=0)
    for order in range(len(points)):
        divided.append(differences[0])
        if order < len(points) - 1:
            differences = [
                (differences[i + 1] - differences[i])
                / (xs[i + order + 1] - xs[i])
                for i in range(len(differences) - 1)
            ]
            maximum = max(maximum, *(bits(v) for v in differences))
    polynomial = [divided[-1]]
    for i in range(len(points) - 2, -1, -1):
        expanded = [Fraction(0)] * (len(polynomial) + 1)
        for power, coefficient in enumerate(polynomial):
            expanded[power] -= xs[i] * coefficient
            expanded[power + 1] += coefficient
        expanded[0] += divided[i]
        polynomial = expanded
        maximum = max(maximum, *(bits(v) for v in polynomial))
    return polynomial, maximum


def horner(coefficients, x):
    value = Fraction(0)
    maximum = 0
    for coefficient in reversed(coefficients):
        value = value * x + coefficient
        maximum = max(maximum, bits(value))
    return value, maximum


def random_fraction(rng):
    bound = 10**30 - 1
    return Fraction(rng.randrange(-bound, bound + 1), rng.randrange(1, bound + 1))


def main():
    rng = random.Random(20261230)
    observed = []
    for case in range(30):
        xs = set()
        while len(xs) < 17:
            xs.add(random_fraction(rng))
        points = [(x, random_fraction(rng)) for x in xs]
        coefficients, maximum = newton(points)
        observed.append(maximum)
        assert len(coefficients) == 17
    print(
        "RANDOM_30_CASES degree=16, 17 distinct x, <=30 decimal digits: "
        f"max_observed_intermediate_bits={max(observed)}, "
        f"median={statistics.median(observed)}"
    )

    xs = set()
    while len(xs) < 200:
        xs.add(random_fraction(rng))
    xs = list(xs)
    hidden = [random_fraction(rng) for _ in range(17)]
    def exact_value(x):
        return sum(c * x**power for power, c in enumerate(hidden))

    basis = [(x, exact_value(x)) for x in xs[:17]]
    gc.collect()
    tracemalloc.start()
    started = time.perf_counter()
    recovered, interpolation_bits = newton(basis)
    evaluation_bits = 0
    for x in xs[17:]:
        actual, observed_bits = horner(recovered, x)
        evaluation_bits = max(evaluation_bits, observed_bits)
        assert actual == exact_value(x)
    elapsed = time.perf_counter() - started
    _, peak_bytes = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    assert recovered == hidden
    print(
        "CONSISTENT_200_ROWS degree=16: "
        f"interpolation_intermediate_bits={interpolation_bits}, "
        f"extra_evaluation_intermediate_bits={evaluation_bits}, "
        f"output_coefficient_bits={max(map(bits, recovered))}, "
        f"elapsed_seconds={elapsed:.4f}, "
        f"tracemalloc_peak_bytes={peak_bytes}"
    )
    print("RESULT: all exact-equality assertions passed")


if __name__ == "__main__":
    main()
