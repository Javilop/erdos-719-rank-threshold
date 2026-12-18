"""Exact interval checks for the threshold article. No external packages."""
from fractions import Fraction as Q
from math import comb, isqrt

K = 2**18
R = K - 1
FIELD = 107021
P = Q(127, 100 * K)
ACCEPT = (1, 1, Q(1, 2), Q(5, 18) * Q(37, 36), Q(1, 4), Q(1, 16), Q(1, 32))


def check(ok, name):
    if not ok:
        raise ValueError(name)


def show(x):
    return f"{float(x):.9f}"  # Display only, after the exact comparison.


def partial(n, q, stop):
    """Bonferroni sum bounding (1 - 1/q)^n from below (odd) or above."""
    return sum(Q((-1)**i * comb(n, i), q**i) for i in range(stop+1))


def binom(n, q, start, stop, flags=ACCEPT):
    return sum(Q(comb(n, j), q**j) * partial(n-j, q, stop) * flags[j]
               for j in range(start, len(flags)))


def mask(q=FIELD, flags=ACCEPT):
    k, r = K, R
    check(q > 2 and all(q % i for i in range(2, isqrt(q)+1)), "odd prime")
    labels = 100*r*r
    p0 = ((1 - Q(comb(r, 2), labels)) * (1 - Q(1, q-1) - Q(labels, q**3))
          * binom(r, q, 0, 19, flags) / q)
    check(p0 > P, "single face")
    g = binom(r-1, q, 1, 20, flags)
    prob4 = Q(k*(k-1), 8*q*q) * (g*g + Q(r-1, q*q))
    check(prob4 / comb(k, 4) <= Q(347, 100*k**4), "four faces")
    check(P * 3 / r <= Q(4, k*k), "two faces")
    check(P * 3 / comb(r, 2) <= Q(8, k**3), "three faces")
    check(k*p0 > Q("1.272"), "displayed lower bound")
    return k*p0, prob4*k**4/comb(k, 4)


def log_below(t):
    """log(t) = 2 atanh((t-1)/(t+1)). All omitted terms are positive."""
    check(t > 1, "log domain")
    x = (t-1) / (t+1)
    return 2 * sum(x**j / j for j in range(1, 202, 2))


def sample(A, B, L, gamma, a, z):
    """Here a is the least value of x^(1/3) in the row."""
    k = K
    gamma, a, z = Q(gamma), Q(a), Q(z)
    s = gamma/(k*a)
    x = a**3
    d = A*gamma*L
    H = Q(A*4, k**2)/x
    check(0 < s < 1 and d > 1, "sample range")
    coins = [H/s, 8*A/(k*gamma**2*a), Q(347, 100)*A/(k*gamma**3)]
    check(max(coins) <= 1, "coin bound")
    loss = (Q(2*A, B) + 2*k*H + H/s*(1+Q(12, k))
            + d/6*(d/k + k*s*H))
    check(loss < 1-z, "loss bound")
    t = d/z
    gain = A*z*(t*log_below(t)-t+1)/(t-1)**2
    check(gain > 1, "independence")
    if A == 13:
        check(d == Q("30.576") and loss < Q(".058") and gain > Q("1.004"), "line I")
    elif A == 5:
        check(d == Q("4.62") and loss < Q(".157") and gain > Q("1.011"), "line II")
    return max(coins), loss, gain


NEAR = (13, 900, 42, ".056", ".4", ".94")
FAR = (5, 64, 22, ".042", 12, ".84")


def exp_below(x, terms):
    y = out = Q(1)
    for i in range(1, terms+1):
        y = y*x/i
        out += y
    return out


def budget(p=P):
    k = K
    # For y=x^(1/3), bound max(Bp,1/(L*y)) on each interval.
    b, l = NEAR[1:3]
    c, j = FAR[1:3]
    u, v = Q(".0048"), Q(".000325")
    y0 = Q(".4")
    check(b*p*5 < Q(1, l) < y0**4 and Q(1, 5*l) < u, "near cut")
    check(c*p*140 < Q(1, j) and Q(1, 140*j) < v, "far cut")
    check(u < y0**3 and v < y0**3 and Q(1, j) < 12**4, "tail")
    check(exp_below(Q("2.64"), 14) > Q(12, 5)**3, "near log")
    check(exp_below(Q(41), 65) > Q(10**8, 140)**3, "far log")
    check(b*p > Q(1, j*12) > c*p, "monotone transition")
    initial = (4*c*p + Q(k, j*10**8))*Q(100, 99)
    charge = (y0**3 + Q(3, l)*(1/y0-Q(1, 5)) + u*Q("2.64")
              + Q(3, j)*(Q(1, 12)-Q(1, 140)) + v*41)
    total = 5*p + initial + charge
    check(total < k*p-1, "final saving")
    check(initial < Q(".001374") and charge < Q(".264673"), "displayed costs")
    check(5*p + Q(".001374") + Q(".264673") < k*p-1, "rounded costs")
    return initial, charge, total


def main():
    for label, fn in [
        ("Mask: lower k*p, upper k^4*w4", mask),
        ("Near: maximum coin, loss, gain", lambda: sample(*NEAR)),
        ("Far: maximum coin, loss, gain", lambda: sample(*FAR)),
        ("Cost: initial, integral, total", budget),
    ]:
        print(label, *(show(x) for x in fn()))
    print("PASS. All comparisons used integers or rational numbers.")


if __name__ == "__main__":
    main()
