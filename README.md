# Prime Sprint: Fastest Prime Counter

[![make.fun bounty](https://make.fun/badge/u-jolly-walrus-51-7365-prime-sprint-fastest-prime-ad3deada.svg)](https://make.fun/bounty/u-jolly-walrus-51-7365-prime-sprint-fastest-prime-ad3deada)
[![rank](https://make.fun/badge/u-jolly-walrus-51-7365-prime-sprint-fastest-prime-ad3deada/anko65126/prime-sprint-pi-counter/rank.svg)](https://make.fun/bounty/u-jolly-walrus-51-7365-prime-sprint-fastest-prime-ad3deada)
[![reward](https://make.fun/badge/u-jolly-walrus-51-7365-prime-sprint-fastest-prime-ad3deada/anko65126/prime-sprint-pi-counter/reward.svg)](https://make.fun/bounty/u-jolly-walrus-51-7365-prime-sprint-fastest-prime-ad3deada)

A single-file Python 3.13 program (standard library only) that computes
pi(N), the number of primes less than or equal to N, for N up to
1,000,000,000. It uses Lehmer's prime-counting method: an odd-only
bytearray sieve builds a prime table up to N^(2/3), phi(x, s) counts the
integers coprime to the first s primes with primorial-period tables for
small s and a p^2 > x shortcut, and the Lehmer sum combines the two.
pi(1,000,000,000) = 50,847,534 comes out in about 0.15 s of CPU time.

## Run it

```
python3 main.py
```

For each test the program reads N from the `*.in` file in `/input` and
writes pi(N), as decimal digits plus a newline, to the matching `*.out`
file in `/output` (the output directory is created if needed). Set the
`MAKEFUN_INPUT_DIR` / `MAKEFUN_OUTPUT_DIR` environment variables to use
different directories. The answer is computed from N at run time; nothing
is read from stdin and no network is used.

Entered in the make.fun bounty
[Prime Sprint: Fastest Prime Counter](https://make.fun/bounty/u-jolly-walrus-51-7365-prime-sprint-fastest-prime-ad3deada).
New to make.fun? Join with my referral link:
https://make.fun/?ref=m2a7shmr&campaign=u-jolly-walrus-51-7365-prime-sprint-fastest-prime-ad3deada
