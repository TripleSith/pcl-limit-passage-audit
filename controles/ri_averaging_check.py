"""
Verificacion independiente de la "condicion de promedio" (3.12)-(3.13) de Ri, arXiv:2601.15685.

Definiciones tomadas del texto:
  a(j) = log2 j  si j = i + 2^(2^k) para algun k in N, i in Z, -k <= i <= k;   a(j) = 1 en otro caso.   (2.2)
  b(j) = 2^(-j-1) * sum_{i=1}^{j} 2^i a(i)                                                            (3.1)
  j0(k) = floor(log2 k) + 1
  S(n) = { l <= n : -k + 2^(2^k) <= l <= 2^(2^k) + 2k para algun k }                                  (3.5)
Afirmacion (3.12): existe n0 tal que para todo n >= n0,  sum_{k=1}^{n} b(j0(2k)) <= 3n.
El paso dudoso: acotar la parte con j0(2k) in S(log2 n + 2) por |S| * max b, cuando el numero de k
con j0(2k) = l es 2^(l-2) (no 1).

Calculo exacto de  A(n) := (1/n) sum_{k=1}^{n} b(j0(2k))  agrupando k por el valor l = j0(2k):
  j0(2k) = floor(log2(2k)) + 1 = floor(log2 k) + 2 = l   <=>   2^(l-2) <= k < 2^(l-1).
"""
from math import log2, floor

def in_window(j, half=1):
    # half=1: ventana de a (semiancho k); half=2: ventana ampliada de b (hasta +2k)
    k = 1
    while True:
        c = 2 ** (2 ** k)
        lo, hi = c - k, c + (k if half == 1 else 2 * k)
        if lo <= j <= hi: return True, k
        if c - k > j: return False, None
        k += 1

def a(j):
    return log2(j) if in_window(j, 1)[0] else 1.0

def make_b(Jmax):
    b = [0.0] * (Jmax + 1)
    acc = 0.0                       # sum_{i<=j} 2^i a(i) escalado: usamos la recursion b(j+1) = (b(j) + a(j+1))/2
    b[1] = a(1) / 4.0 * 2           # b(1) = 2^{-2} * 2 * a(1) = 1/2 (a(1)=1)
    b[1] = 0.5
    for j in range(1, Jmax):
        b[j + 1] = (b[j] + a(j + 1)) / 2.0
    return b

def A_of_n(n, b):
    # suma exacta agrupando por l
    total = 0.0
    l = 2
    while 2 ** (l - 2) <= n:
        lo, hi = 2 ** (l - 2), min(2 ** (l - 1) - 1, n)
        cnt = hi - lo + 1
        total += cnt * b[l]
        l += 1
    return total / n

if __name__ == "__main__":
    Jmax = 400
    b = make_b(Jmax)
    # sanity: Lema 3.1 dice b(j) <= log2 j en ventanas ampliadas, <= 2 fuera; y b(1)=1/2, b(2)=3/4
    print("b(1)=%.3f b(2)=%.3f b(3)=%.3f b(4)=%.3f  (texto: 1/2, 3/4, (3+4log2 3)/8=%.3f, <=2)" % (b[1], b[2], b[3], b[4], (3 + 4 * log2(3)) / 8))
    viol = [j for j in range(2, Jmax + 1) if (in_window(j, 2)[0] and b[j] > log2(j) + 1e-12) or (not in_window(j, 2)[0] and b[j] > 2 + 1e-12)]
    print("violaciones del Lema 3.1 en 2..%d:" % Jmax, viol or "ninguna (implementacion consistente con el texto)")
    print()
    print("A(n) = (1/n) sum_{k<=n} b(j0(2k));  (3.12) afirma A(n) <= 3 para todo n >= n0")
    print(f"{'p (n=2^p)':>10} {'A(n)':>8} {'log2 n+2 en ventana?':>22} {'log2 log2 n':>12}")
    for p in [4, 8, 12, 13, 14, 15, 16, 17, 18, 20, 30, 60, 62, 63, 64, 65, 66, 70, 100, 250, 254, 255, 256, 257, 258, 260, 300]:
        n = 2 ** p
        ok, k = in_window(p + 2, 2)
        print(f"{p:>10} {A_of_n(n, b):>8.3f} {('si, k=%d' % k) if ok else 'no':>22} {log2(p):>12.2f}")
    print()
    print("Maximo de A(n) sobre n = 2^p, p <= 400:")
    best = max(((A_of_n(2 ** p, b), p) for p in range(2, 398)))
    print("  A = %.3f en p = %d (n = 2^%d);  log2 log2 n = %.2f" % (best[0], best[1], best[1], log2(best[1])))
