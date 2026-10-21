"""
Verificacion independiente de la Definicion 17 y el Teorema 4 de Mishra, arXiv:2504.10494.

Definiciones del texto:  L_1(x) = log(e + x),  L_{j+1}(x) = log(e + L_j(x));
  Phi(r) = prod_{j>=1} (1 + L_j(r))^(-delta_j),  con delta_j > 0 y sum_j delta_j / j! = infinito.
Teorema 4: condicion sobre el dato  ||(-Delta)^{1/4} u0||_{L^q} <= C0 / prod_j (1 + L_j(||u0||))^{delta_j}.

Hechos elementales:
  (a) L_j(x) >= 1 para todo j >= 1 y x >= 0  (porque log(e + y) >= log e = 1 si y >= 0).
  (b) L_j(x) converge, cuando j -> inf, al punto fijo x* de x = log(e + x), para todo x >= 0.
  (c) 1 + L_j >= 2  =>  prod_{j<=N} (1 + L_j)^{delta_j} >= 2^{sum_{j<=N} delta_j}.
  (d) sum delta_j / j! = inf  =>  sum delta_j = inf  (delta_j >= delta_j / j!).
Conclusion: el producto diverge, Phi == 0, el lado derecho de (12) es 0 y (12) fuerza u0 = 0.
"""
from math import log, e

def L(j, x):
    v = x
    for _ in range(j):
        v = log(e + v)
    return v

def log10_prod_N(N, r, delta):
    from math import log10
    return sum(delta(j) * log10(1 + L(j, r)) for j in range(1, N + 1))

if __name__ == "__main__":
    xs = [0.0, 1.0, 10.0, 1e6]
    print("Punto fijo x* de x = log(e+x):", end=" ")
    x = 1.0
    for _ in range(200): x = log(e + x)
    print(f"{x:.6f}")
    print("\n(a),(b): L_j(r) para varios r y j")
    print(f"{'j':>4}" + "".join(f"{('r=%g' % r):>14}" for r in xs))
    for j in [1, 2, 3, 5, 10, 30]:
        print(f"{j:>4}" + "".join(f"{L(j, r):>14.6f}" for r in xs))
    print("Todos los L_j(r) >= 1 y convergen a x* ~ 1.42 sea cual sea r: infinitos niveles no aportan decaimiento en r.\n")

    print("(c),(d): log10 del producto truncado prod_{j<=N}(1+L_j(r))^{delta_j}.")
    print("   delta_j = 1: NO cumple la hipotesis del paper (sum 1/j! = e-1 < inf); el Teorema 31(1) del paper afirma que")
    print("   inf delta_j > 0 implica sum delta_j/j! = inf, y delta_j = 1 es contraejemplo. delta_j = j!: SI cumple (sum 1 = inf).")
    for name, delta in [("delta_j = 1", lambda j: 1.0), ("delta_j = j!", lambda j: float(__import__('math').factorial(j)))]:
        print(f"\n   {name}:")
        print(f"{'N':>6}" + "".join(f"{('log10 prod, r=%g' % r):>22}" for r in xs) + f"{'log10 cota 2^sum':>18}")
        from math import log10
        for N in [1, 2, 3, 5, 8, 12]:
            s = sum(delta(j) for j in range(1, N + 1))
            print(f"{N:>6}" + "".join(f"{log10_prod_N(N, r, delta):>22.3f}" for r in xs) + f"{s*log10(2):>18.3f}")
    print("\nCon sum delta_j = inf el producto diverge para TODO r (ya con delta_j = j! supera 1e30 en N = 5).")
    print("=> Phi(r) = 1/producto = 0 para todo r; la condicion (12) es ||(-Delta)^{1/4}u0||_{Lq} <= 0; solo u0 = 0 la cumple.")
    print("=> El espacio de la Definicion 17, {f : ||(-Delta)^{1/4}f||_{Lq} <= C Phi(||f||)}, es {0}.")
