# Reproducing the numerical and finite checks

From the repository root, with Python 3.10 or later and its standard library, run

```sh
python3 -B checks/verify.py
```

The driver runs the three programs separately and checks their output against [counts.txt](counts.txt). Times and machine names play no part in the comparison.

- [arithmetic.py](arithmetic.py) checks primality by trial division, bounds the single-face and four-face probabilities by Bonferroni sums, tests both sampling rows and evaluates the cost. The inequalities use rational numbers throughout. The log estimate uses a positive truncated series for twice the inverse hyperbolic tangent. Printed decimals are rounded after the comparisons.
- [patterns.py](patterns.py) checks the six-colour system, the second colour level, all sign assignments on five points and the alternating tests on five and six labels. The comparisons for private members and shared owners use labelled local patterns and can count equivalent configurations more than once.
- [controls.py](controls.py) separately evaluates the binomial probabilities and estimates at 70 decimal digits as a diagnostic. It tests that seven altered inputs fail at the intended checks, including invalid marking probabilities and a sampling parameter that violates the independence inequality.

The combinatorial reductions, the probability argument and their application to arbitrary ground sets are proved in [the paper](../paper.pdf).
