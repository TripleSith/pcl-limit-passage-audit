"""
Verificacion independiente del paso (1.11) de Chae, arXiv:0711.2453v1.

Desigualdad diferencial del texto (viscosidad descartada):
    dX/ds <= -kappa * X^(11/6),   X(s) = ||D^3 V(s)||_{L^2},  kappa = 6 alpha/5 - C0 ||v0||^(1/6) > 0.
El texto afirma (1.11):
    X(s) <= X0 / (1 + kappa X0^(5/6) s)^(6/5).
Integracion exacta por separacion de variables (u = X^(-5/6), u' = (5/6) kappa):
    X(s) <= X0 / (1 + (5/6) kappa X0^(5/6) s)^(6/5).
Se compara numericamente la solucion de la EDO con igualdad contra ambas formulas.
Despues se calcula K = alpha/kappa (texto) y K' = alpha/((5/6) kappa) (correcto) y se comprueba
si la condicion (1.17) K < 1 es alcanzable.
"""
from mpmath import mp, mpf, odefun

mp.dps = 30

def exact_ode(kappa, X0, s):
    f = odefun(lambda s, X: -kappa * X**(mpf(11)/6), 0, X0)
    return f(s)

def text_formula(kappa, X0, s):
    return X0 / (1 + kappa * X0**(mpf(5)/6) * s)**(mpf(6)/5)

def correct_formula(kappa, X0, s):
    return X0 / (1 + mpf(5)/6 * kappa * X0**(mpf(5)/6) * s)**(mpf(6)/5)

if __name__ == "__main__":
    kappa, X0 = mpf('1.3'), mpf('2.0')
    print(f"EDO X' = -kappa X^(11/6), kappa={kappa}, X0={X0}")
    print(f"{'s':>6} {'EDO exacta':>14} {'formula texto':>14} {'formula (5/6)':>14}")
    for s in [mpf('0.5'), mpf(1), mpf(3), mpf(10)]:
        print(f"{float(s):>6.1f} {float(exact_ode(kappa, X0, s)):>14.8f} {float(text_formula(kappa, X0, s)):>14.8f} {float(correct_formula(kappa, X0, s)):>14.8f}")
    print("La formula del texto queda por DEBAJO de la solucion exacta: como cota superior es falsa; la correcta lleva el factor 5/6.\n")

    C0v = mpf(1)   # C0 ||v0||^(1/6), normalizado a 1
    print("Condicion (1.17): K < 1 con K = alpha/kappa.  kappa_texto = 6a/5 - C0v ;  kappa_correcta = (5/6)kappa_texto = a - (5/6) C0v")
    print(f"{'alpha':>8} {'K texto':>10} {'K correcto':>12}")
    for a in [mpf(6), mpf(10), mpf(100), mpf(10**4), mpf(10**8)]:
        kt = mpf(6)/5 * a - C0v
        kc = a - mpf(5)/6 * C0v
        print(f"{float(a):>8.0f} {float(a/kt):>10.5f} {float(a/kc):>12.8f}")
    print("Con la constante correcta K = alpha/(alpha - c) > 1 para TODO alpha: la condicion K < 1 de (1.17) es inalcanzable,")
    print("y la desigualdad y' <= c y^K con K > 1 solo da control local en tiempo (explosion de la EDO de comparacion).")
