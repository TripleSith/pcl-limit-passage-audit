"""
Segunda verificacion, INDEPENDIENTE de ri_averaging_check.py, de la condicion de promedio (3.12)
de Ri, arXiv:2601.15685. Diferencias con el primer script:
  - b(j) se calcula por la formula directa b(j) = 2^(-j-1) sum_{i<=j} 2^i a(i) (no por recursion);
  - la suma sum_{k=1}^{n} b(j0(2k)) se hace por ENUMERACION DIRECTA de k (no agrupando por l);
  - se imprime una tabla pequena (n = 16) fila a fila para comprobar a mano;
  - se reproduce la descomposicion del texto (parte fuera de S y parte dentro de S) y se compara
    la cota del texto |S| * max b con la suma real de la parte dentro de S;
  - se prueban lecturas alternativas: j0 con parte entera, b(j0(k)) en vez de b(j0(2k)).
LECTURA PRINCIPAL (cotejada en el PDF, p. 11 y p. 13): (3.8) j0(k) = ceil(log2 k) + 1, y en p. 13
"j0(2k) = ceil(log2 k) + 2"; la suma de (3.11) es sobre enteros k = 1..n; la parte dentro de S se
acota en (3.12) por |S(ceil(log2 n) + 2)| * max b.
"""
from math import log2, floor, ceil
from fractions import Fraction

def windows(upto):
    """Ventanas de a: [2^(2^k) - k, 2^(2^k) + k]; ampliadas de b/S: [2^(2^k) - k, 2^(2^k) + 2k]."""
    W = []
    k = 1
    while 2 ** (2 ** k) - k <= upto:
        c = 2 ** (2 ** k); W.append((k, c - k, c + k, c + 2 * k)); k += 1
    return W

def a(j, W):
    for k, lo, hi, _ in W:
        if lo <= j <= hi: return log2(j)
    return 1.0

def b_direct(j, W):
    return 2.0 ** (-j - 1) * sum(2.0 ** i * a(i, W) for i in range(1, j + 1))

def in_S(l, W):
    return any(lo <= l <= hi2 for k, lo, hi, hi2 in W)

def j0(k, mode='ceil'):     # (3.8): j0(k) = ceil(log2 k) + 1  (mode='floor' solo como lectura alternativa)
    return (floor(log2(k)) if mode == 'floor' else ceil(log2(k))) + 1

def suma_directa(n, bt, mode='ceil', doble=True):
    return sum(bt[j0(2 * k if doble else k, mode)] for k in range(1, n + 1))

if __name__ == "__main__":
    W = windows(500)
    bt = {j: b_direct(j, W) for j in range(1, 420)}
    print("Sanidad: b(1)=%.4f b(2)=%.4f b(3)=%.4f (texto: 0.5, 0.75, %.4f); max b(j) fuera de ventanas ampliadas, j<=400: %.4f" %
          (bt[1], bt[2], bt[3], (3 + 4 * log2(3)) / 8, max(bt[j] for j in range(2, 401) if not in_S(j, W))))
    print("Ventanas de a (k, inicio, fin):", [(k, lo, hi) for k, lo, hi, _ in W[:3]])
    print()
    n = 16
    print("Tabla para comprobar a mano, n = %d (log2 n + 2 = %d, que esta en la ventana ampliada [3,6] de k=1):" % (n, int(log2(n)) + 2))
    print(f"{'k':>3} {'2k':>4} {'j0(2k)':>7} {'a(j0)':>6} {'b(j0(2k))':>10} {'j0 en S?':>9}")
    tot = 0.0
    for k in range(1, n + 1):
        l = j0(2 * k); tot += bt[l]
        print(f"{k:>3} {2*k:>4} {l:>7} {a(l,W):>6.3f} {bt[l]:>10.4f} {'si' if in_S(l,W) else 'no':>9}")
    print("suma = %.4f ; A(16) = suma/16 = %.4f ; cota del texto: 3" % (tot, tot / n))
    print()
    print("Enumeracion directa de A(n) = (1/n) sum_{k<=n} b(j0(2k)) para n = 2^p (sin agrupar):")
    print(f"{'p':>4} {'A(n) directa':>13} {'parte fuera de S / n':>21} {'parte dentro de S / n':>22} {'cota del texto |S|*max b / n':>28}")
    for p in [4, 8, 12, 14, 15, 16, 17, 18]:
        n = 2 ** p
        fuera = dentro = 0.0
        for k in range(1, n + 1):
            l = j0(2 * k)
            if in_S(l, W): dentro += bt[l]
            else: fuera += bt[l]
        m = p + 2
        S = [l for l in range(1, m + 1) if in_S(l, W)]
        cota_texto = len(S) * max((bt[l] for l in S), default=0.0)
        print(f"{p:>4} {(fuera+dentro)/n:>13.4f} {fuera/n:>21.4f} {dentro/n:>22.4f} {cota_texto/n:>28.6f}")
    print("  La columna 'cota del texto' es lo que (3.12)-(3.13) usa para la parte dentro de S: |S(log2 n+2)| * max b.")
    print("  Es minuscula porque cuenta cada indice diadico l una vez; la 'parte dentro de S' real suma sobre todos los k con j0(2k) = l.")
    print()
    print("Lecturas alternativas (n = 2^17):")
    n = 2 ** 17
    for mode, doble, nombre in [('ceil', True, 'j0 = ceil(log2 k)+1,  b(j0(2k))  [lectura principal, (3.8)]'),
                                ('floor', True, 'j0 = floor(log2 k)+1, b(j0(2k))'),
                                ('floor', False, 'j0 = floor(log2 k)+1, b(j0(k))'),
                                ('ceil', False, 'j0 = ceil(log2 k)+1,  b(j0(k))')]:
        print("  %-52s A = %.3f" % (nombre, suma_directa(n, bt, mode, doble) / n))
    print()
    print("Contraste: si la suma fuera sobre INDICES DIADICOS l <= log2 n + 2 (lo que el texto acota), entonces")
    for p in [15, 17, 258]:
        m = p + 2
        print("  p=%d: (1/m) sum_{l<=m} b(l) = %.3f  (acotado, como afirma el texto), pero A(2^p) = %.3f" %
              (p, sum(bt[l] for l in range(1, m + 1)) / m, (suma_directa(2 ** p, bt) / 2 ** p) if p <= 18 else float('nan')))
    print("  (para p = 258 la enumeracion directa no es viable: ver la tabla agrupada siguiente)")
    print()
    print("Calculo exacto agrupado con la lectura principal (techo): j0(2k) = l  <=>  2^(l-3) < k <= 2^(l-2).")
    print("Se comprueba primero que coincide con la enumeracion directa en p <= 18.")
    def A_group_ceil(n):
        # k = 1 da j0(2) = 2 (termino aparte); para l >= 3, j0(2k) = l  <=>  2^(l-3) < k <= 2^(l-2).
        # (Version anterior omitia el termino k = 1: diferencia b(2)/n, senalada en revision externa el 27-09.)
        tot = bt[2]; l = 3
        while 2 ** (l - 3) < n:
            lo, hi = 2 ** (l - 3) + 1, min(2 ** (l - 2), n)
            if hi >= lo: tot += (hi - lo + 1) * bt[l]
            l += 1
        return tot / n
    for p in [15, 17]:
        print("  p=%d: directa %.4f  agrupada %.4f" % (p, suma_directa(2 ** p, bt) / 2 ** p, A_group_ceil(2 ** p)))
    print(f"{'p':>5} {'A(2^p) techo':>13} {'ceil(log2 n)+2 en S?':>21} {'log2 log2 n':>12}")
    for p in [12, 14, 15, 16, 17, 18, 20, 100, 252, 253, 254, 255, 256, 257, 258, 259, 260, 300]:
        m = p + 2
        print(f"{p:>5} {A_group_ceil(2 ** p):>13.3f} {'si' if in_S(m, W) else 'no':>21} {log2(p):>12.2f}")
    best = max((A_group_ceil(2 ** p), p) for p in range(2, 398))
    print("  maximo en p <= 397: A = %.3f en p = %d" % best)

    print()
    print("Prueba analitica (familia infinita, sin umbral n0 posible): J_m = 2^(2^m), n_m = 2^(J_m - 2).")
    print("  Exactamente la mitad de los k <= n_m cumplen j0(2k) = J_m (los k con 2^(J_m-3) < k <= 2^(J_m-2)),")
    print("  y b(J_m) >= 2^(-J_m-1) * 2^(J_m) a(J_m) = a(J_m)/2 = log2(J_m)/2 = 2^(m-1)  (J_m esta en la ventana de a).")
    print("  Luego A(n_m) >= (1/2) b(J_m) >= 2^(m-2) -> infinito. Verificacion (agrupado exacto, pesos 2^(l-J-1)):")
    def A_family(m):
        J = 2 ** (2 ** m)
        bl = [None, 0.5]
        for j in range(1, J): bl.append((bl[-1] + a(j + 1, W)) / 2)
        tot = bl[2] * 2.0 ** (-(J - 2))                      # k = 1
        for l in range(3, J + 1): tot += bl[l] * 2.0 ** (l - J - 1)   # cnt/n = (2^(l-2) - 2^(l-3)) / 2^(J-2)
        return J, tot, bl[J]
    Wbig = windows(70000)
    print(f"  {'m':>3} {'J_m':>7} {'n_m':>10} {'A(n_m)':>10} {'b(J_m)':>9} {'2^(m-1)':>8} {'2^(m-2)':>8}")
    for m in [1, 2, 3, 4]:
        W = Wbig
        J, A, bJ = A_family(m)
        print(f"  {m:>3} {J:>7} {'2^%d' % (J-2):>10} {A:>10.6f} {bJ:>9.4f} {2**(m-1):>8} {2**(m-2):>8.1f}")
