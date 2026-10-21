#!/usr/bin/env python3
"""Check the averaging estimate (3.12) in Ri, arXiv:2601.15685v1.

Three cross-checks:
  1. b(j) from its defining finite sum (for moderate j), and A(n) by
     enumerating *each integer* k=1,...,n.
  2. A(2**p) by exact multiplicities of the dyadic indices, including j=2.
  3. b(j) and A(2**p) by independent O(p) recurrences, allowing extremely
     large n without constructing n or enumerating its integer summands.

The script verifies a counterexample to the step bounding the special-index
sum by |S| * max(b), and illustrates the analytic unboundedness argument.
All reported quantities are floating approximations; the final lower bound
A(2**(J-2)) >= 2**(m-2), J=2**(2**m), is exact.
"""
from math import isclose, ldexp, log2


def windows(upto):
    result = []
    m = 1
    while True:
        center = 1 << (1 << m)   # J_m = 2^(2^m)
        if center - m > upto:
            break
        result.append((m, center - m, center + m, center + 2*m))
        m += 1
    return result


def a(j, W):
    return next((log2(j) for _, lo, hi, _ in W if lo <= j <= hi), 1.0)


def in_S(j, W):
    return any(lo <= j <= hi_extended for _, lo, _, hi_extended in W)


def b_from_definition(j, W):
    # Equivalent to 2^(-j-1) * sum_{i=1}^j 2^i*a(i), but numerically stable.
    return sum(ldexp(a(i, W), i-j-1) for i in range(1, j+1))


def j0(k):
    # Exact integer version of ceil(log2(k))+1. No floating-point boundary risk.
    if k < 1:
        raise ValueError('k must be positive')
    return (k-1).bit_length()+1


def direct_A(n, b):
    return sum(b[j0(2*k)] for k in range(1, n+1))/n


def grouped_A_power_of_two(p, b):
    # For n=2^p, l=2 occurs once (k=1). For l>=3, its multiplicity is 2^(l-3).
    return ldexp(b[2], -p) + sum(
        ldexp(b[l], l-p-3) for l in range(3, p+3)
    )


def recurrence(p_max, W):
    # b(j+1) = (b(j)+a(j+1))/2 and A_p=(A_{p-1}+b(p+2))/2.
    b = [0.0]*(p_max+3)
    A = [0.0]*(p_max+1)
    for j in range(1, p_max+3):
        b[j] = 0.5*(b[j-1] + a(j,W))
        if j == 2:
            A[0] = b[2]
        elif j > 2:
            A[j-2] = 0.5*(A[j-3] + b[j])
    return b, A


def main():
    m_max = 4
    J_max = 1 << (1 << m_max)  # 65,536; p_max=65,534
    W = windows(J_max)
    b, A = recurrence(J_max-2, W)

    # Independent check of the formula defining b(j).
    for j in range(1, 420):
        assert isclose(b[j], b_from_definition(j,W), rel_tol=1e-13, abs_tol=1e-13)
    print('PASS: defining sum and recurrence for b(j), j=1..419')

    # Independent enumeration of every k, exact multiplicity grouping,
    # and averaged recurrence. Include p=0 to catch the j=2 endpoint.
    for p in range(19):
        x = direct_A(1 << p, b)
        y = grouped_A_power_of_two(p, b)
        z = A[p]
        assert isclose(x,y,rel_tol=1e-12,abs_tol=1e-12)
        assert isclose(x,z,rel_tol=1e-12,abs_tol=1e-12)
    print('PASS: direct enumeration == correct grouping == averaged recurrence, p=0..18')

    print('\nn=16:')
    special = []
    for l in range(2, 7):
        count = sum(j0(2*k)==l for k in range(1,17))
        print(f'  l={l}, multiplicity={count}, b(l)={b[l]:.9f}, in S={in_S(l,W)}')
        if in_S(l,W): special.extend([b[l]]*count)
    S = [l for l in range(1,7) if in_S(l,W)]
    claimed_bound = len(S)*max(b[l] for l in S)
    print(f'  actual special-index sum={sum(special):.9f}')
    print(f'  |S(6)|*max(b)={claimed_bound:.9f}')
    assert sum(special)>claimed_bound
    print('PASS: (3.12) intermediate |S|*max(b) bound is violated')

    print('\nAverage A(2^p) = 2^(-p) sum_{k=1}^{2^p} b(j0(2k)):')
    for p in (4,14,15,16,17,18,100,254,255,256,257,258,300):
        print(f'  p={p:>3}, A={A[p]:.9f}')

    print('\nArbitrarily late violations: J_m=2^(2^m), p=J_m-2')
    for m in range(1,m_max+1):
        J = 1 << (1 << m)
        p = J-2
        lower_bound = 2.0**(m-2)
        assert A[p]+1e-12 >= lower_bound
        print(f'  m={m}, J={J}, p={p}, b(J)={b[J]:.9f}, '
              f'A(2^p)={A[p]:.9f}, exact lower bound={lower_bound:g}')

    print('\nProof: at n=2^(J_m-2), exactly n/2 values of k map to j0(2k)=J_m;')
    print('b(J_m) >= a(J_m)/2 = 2^(m-1), so A(n) >= 2^(m-2) -> infinity.')
    print('This contradicts the uniform bound in (3.12) for every possible n0.')


if __name__ == '__main__':
    main()
