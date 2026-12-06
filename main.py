#!/usr/bin/env python3
"""Prime Sprint entry: count primes up to N with Lehmer's prime-counting method.

Reads N from the single *.in file in the input directory and writes pi(N)
to the matching *.out file in the output directory. Directories default to
/input and /output and can be overridden with the MAKEFUN_INPUT_DIR and
MAKEFUN_OUTPUT_DIR environment variables.
"""

import os
from bisect import bisect_right
from functools import lru_cache
from math import isqrt
from pathlib import Path


def build_prime_table(limit):
    """Return the list of primes <= limit via an odd-only bytearray sieve."""
    if limit < 2:
        return []
    half = (limit + 1) // 2
    flags = bytearray(b"\x01") * half
    flags[0] = 0
    root = isqrt(limit)
    step = 3
    while step <= root:
        if flags[step // 2]:
            start = (step * step) // 2
            flags[start::step] = b"\x00" * ((half - 1 - start) // step + 1)
        step += 2
    primes = [2]
    primes.extend(2 * i + 1 for i in range(1, half) if flags[i])
    return primes


# Primorial tables for the first six primes let phi(x, s) answer in O(1)
# for small s: numbers coprime to the first s primes repeat every
# primorial(s) integers, with prod(p - 1) survivors per period.
_FIRST_PRIMES = (2, 3, 5, 7, 11, 13)
_PERIODS = []
_SURVIVORS = []
_TABLES = []


def _prepare_small_phi():
    period = 1
    survivors = 1
    for s, p in enumerate(_FIRST_PRIMES):
        period *= p
        survivors *= p - 1
        _PERIODS.append(period)
        _SURVIVORS.append(survivors)
        table = [0] * period
        count = 0
        small = _FIRST_PRIMES[: s + 1]
        for r in range(period):
            ok = True
            for q in small:
                if r % q == 0:
                    ok = False
                    break
            if ok:
                count += 1
            table[r] = count
        _TABLES.append(table)


_prepare_small_phi()


class PrimeCounter:
    """Lehmer prime counter backed by a sieve table up to limit."""

    def __init__(self, limit):
        self.limit = limit
        self.primes = build_prime_table(limit)

    def pi_table(self, x):
        return bisect_right(self.primes, x)

    @lru_cache(maxsize=None)
    def phi(self, x, s):
        """Count integers in [1, x] coprime to the first s primes."""
        if s <= 6:
            if s == 0:
                return x
            period = _PERIODS[s - 1]
            return (x // period) * _SURVIVORS[s - 1] + _TABLES[s - 1][x % period]
        p = self.primes[s - 1]
        if p >= x:
            return 1
        if p * p > x and x <= self.limit:
            # Every composite <= x has a prime factor below p, so the
            # survivors are 1 plus the primes in (p, x]: no recursion.
            return self.pi_table(x) - s + 1
        return self.phi(x, s - 1) - self.phi(x // p, s - 1)

    @lru_cache(maxsize=None)
    def pi(self, x):
        """Return pi(x), the number of primes <= x."""
        if x < self.limit:
            return self.pi_table(x)
        a = self.pi_table(_fourth_root(x))
        b = self.pi_table(isqrt(x))
        c = self.pi_table(_cube_root(x))
        total = self.phi(x, a) + (b + a - 2) * (b - a + 1) // 2
        primes = self.primes
        for i in range(a, b):
            w = x // primes[i]
            total -= self.pi(w)
            if i < c:
                bi = self.pi_table(isqrt(w))
                for j in range(i, bi):
                    total -= self.pi(w // primes[j]) - j
        return total


def _fourth_root(x):
    r = int(round(x ** 0.25))
    while (r + 1) ** 4 <= x:
        r += 1
    while r ** 4 > x:
        r -= 1
    return r


def _cube_root(x):
    r = int(round(x ** (1.0 / 3.0)))
    while (r + 1) ** 3 <= x:
        r += 1
    while r ** 3 > x:
        r -= 1
    return r


def count_primes(n):
    if n < 2:
        return 0
    limit = int(n ** (2.0 / 3.0)) + 100
    counter = PrimeCounter(limit)
    return counter.pi(n)


def main():
    in_dir = Path(os.environ.get("MAKEFUN_INPUT_DIR") or "/input")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    inputs = sorted(in_dir.glob("*.in"))
    if not inputs:
        inputs = sorted(p for p in in_dir.iterdir() if p.is_file())
    for src in inputs:
        n = int(src.read_text(encoding="utf-8").strip())
        answer = count_primes(n)
        dst = out_dir / (src.stem + ".out")
        dst.write_text(f"{answer}\n", encoding="utf-8")


if __name__ == "__main__":
    main()
