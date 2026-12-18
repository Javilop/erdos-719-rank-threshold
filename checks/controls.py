"""Independent arithmetic cross-checks and deliberate failing inputs."""
from decimal import Decimal as D, localcontext
from fractions import Fraction as Q
from arithmetic import K, R, FIELD, ACCEPT, NEAR, FAR, check, budget, mask, sample
from math import comb


def replay():
    with localcontext() as ctx:
        ctx.prec = 70
        k, q = D(K), D(FIELD)
        r = k-1
        flags = [D(f.numerator)/D(f.denominator) for f in ACCEPT]

        def binomial(n, first):
            return sum(D(comb(n, j))*q**(-j)*(1-1/q)**(n-j)*flags[j]
                       for j in range(first, len(flags)))
        p = binomial(R, 0) * (1-(r-1)/(200*r)) * (1-1/(q-1)-100*r*r/q**3)/q
        g = binomial(R-1, 1)
        w = (g*g+(r-1)/q**2)*k*r/(8*q*q*comb(K, 4))
        a, b = mask()
        check(abs(k*p - D(a.numerator)/D(a.denominator)) < D('1e-8'), "density replay")
        check(abs(k**4*w - D(b.numerator)/D(b.denominator)) < D('1e-8'), "fourth replay")
        for A, B, L, gamma, low, z in (NEAR, FAR):
            s = D(gamma)/(k*D(low))
            x = D(low)**3
            j = [(A*s*w0/x, A*w0/x/s**(i-1)) for i, w0 in
                 [(2, 4/k**2), (3, 8/k**3), (4, D('3.47')/k**4)]]
            d = k*(A*s/x)*(L*x*D(low))
            total = D(A*4)/(2*B) + 2*k*j[0][0]/s
            total += (j[0][0] + (2+6)*j[1][0])/s**2
            total += d/6*(d/k + k*j[0][0])
            gain = A*D(z)
            t = d/D(z)
            gain *= (t*t.ln()-t+1)/(t-1)**2
            check(max(t0[1] for t0 in j) < 1 and total < 1-D(z) and gain > 1, "sample replay")
        print("PASS. Direct decimal cross-check at 70 digits.")


def expect(name, fn):
    try:
        fn()
    except ValueError as exc:
        check(str(exc) == name, f"wrong reason for {name}: {exc}")
    else:
        raise RuntimeError(f"accepted manipulation: {name}")
    print("Rejected:", name)


if __name__ == "__main__":
    replay()
    expect("odd prime", lambda: mask(q=FIELD+1))
    expect("single face", lambda: mask(flags=ACCEPT[:3]))
    expect("four faces", lambda: mask(flags=ACCEPT[:3]+(Q(1, 3),)+ACCEPT[4:]))
    expect("coin bound", lambda: sample(13, 900, 42, ".055", ".4", ".94"))
    expect("loss bound", lambda: sample(13, 700, 42, ".056", ".4", ".94"))
    expect("independence", lambda: sample(13, 900, 43, ".056", ".4", ".94"))
    expect("final saving", lambda: budget(p=Q(126, 100*K)))
