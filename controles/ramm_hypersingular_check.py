"""
Verificacion independiente del cambio de marco en Ramm, arXiv:1904.11569v2 (= Contrib. Math. 2, 2020;
misma tesis que "Navier-Stokes equations paradox", Rep. Math. Phys. 88, 2021).

Cadena del texto:  (60)  b(t) <= b0(t) + c int_0^t (t-s)^{-5/4} b(s) ds   [clasica, por Minkowski]
                   (63)  psi = b0 - c c1 Phi_{-1/4} * psi                  [regularizada: Phi_lambda = t_+^{lambda-1}/Gamma(lambda)]
                   "en la Seccion 4 se probo b <= psi"; psi(0) = 0  =>  b(0) = 0  =>  "el NSP no tiene solucion".
Hechos comprobados aqui:
 (a) el lado derecho clasico de (60) es +infinito para toda b continua con b(t) > 0: (60) clasica es vacua;
 (b) el objeto regularizado -c c1 Phi_{-1/4} * b es -c c1 D^{1/4} b (derivada de Riemann-Liouville); para b con
     b(0) > 0 vale D^{1/4} b ~ b(0) t^{-1/4}/Gamma(3/4) -> +inf cuando t -> 0, luego el lado derecho de la (60)
     regularizada tiende a -inf mientras el izquierdo es >= 0: la desigualdad regularizada es FALSA cerca de t = 0
     para cualquier b que valga lo que vale la de Navier-Stokes (b(0) = ||grad v0|| > 0);
 (c) la solucion psi de la ecuacion regularizada cumple psi(0) = 0 aunque b0(0) > 0: psi ~ a t^{1/4}. Es una
     propiedad de la ecuacion fraccionaria, no de Navier-Stokes;
 (d) el certificado de positividad (Remark 3.1) es para (I - B)^{-1} = sum B^j; la ecuacion (29)/(39) es con I + B,
     cuya inversa sum (-B)^j alterna signos: (I + B) z >= 0 no implica z >= 0.
"""
from math import gamma, exp
import numpy as np

G34 = gamma(0.75)

def RL_D14(f, t, n=20000):
    """D^{1/4} f (t) = (1/Gamma(3/4)) d/dt int_0^t (t-s)^{-1/4} f(s) ds, por diferencia finita del integral."""
    def I(tt):
        s = np.linspace(0, tt, n + 1)[:-1] + tt / (2 * n)        # puntos medios (evita s = tt)
        return np.sum((tt - s) ** (-0.25) * f(s)) * (tt / n) / G34
    h = t * 1e-3
    return (I(t + h) - I(t - h)) / (2 * h)

if __name__ == "__main__":
    print("(a) Integral clasica de (60) con nucleo (t-s)^(-5/4), b = 1, t = 1, truncada en s <= t - eps:")
    for eps in [1e-1, 1e-2, 1e-3, 1e-4]:
        val = 4 * (eps ** (-0.25) - 1.0)      # int_0^{1-eps} (1-s)^{-5/4} ds = 4(eps^{-1/4} - 1)
        print(f"    eps = {eps:g}: {val:10.2f}")
    print("    -> diverge como 4 eps^(-1/4): el lado derecho clasico de (60) es +inf; la desigualdad no dice nada.\n")

    print("(b) D^{1/4} de b = 1 y de b = exp(-t) (b(0) = 1) cerca de t = 0, frente a b(0) t^(-1/4)/Gamma(3/4):")
    print(f"    {'t':>8} {'D^1/4[1]':>10} {'D^1/4[e^-t]':>12} {'t^-1/4/G(3/4)':>14}")
    for t in [1.0, 0.1, 0.01, 0.001]:
        print(f"    {t:>8g} {RL_D14(lambda s: np.ones_like(s), t):>10.3f} {RL_D14(lambda s: np.exp(-s), t):>12.3f} {t**(-0.25)/G34:>14.3f}")
    print("    -> D^{1/4} b -> +inf; el lado derecho regularizado b0 - c c1 D^{1/4} b -> -inf < 0 <= b(t).")
    print("       La (60) regularizada es falsa cerca de t = 0 para toda b continua con b(0) > 0.\n")

    print("(c) Solucion psi de psi = g - B psi, B = (c c1)^{-1} Phi_{1/4}*, g = (c c1)^{-1} Phi_{1/4}*b0, con b0 = exp(-t), c c1 = 1:")
    N = 4000; T = 1.0; h = T / N; t = np.linspace(h, T, N)
    # discretizacion producto-rectangulo de Phi_{1/4}*f (t_i) = (1/G(1/4)) int_0^{t_i} (t_i - s)^{-3/4} f(s) ds
    G14 = gamma(0.25)
    def conv(fvals, i):
        s = t[:i]; w = ((t[i] - s + h) ** 0.25 - (t[i] - s) ** 0.25) * 4 / G14   # integral exacta del nucleo en cada celda
        return np.sum(w * fvals[:i])
    b0 = np.exp(-t); g = np.array([conv(b0, i) + 0 for i in range(N)])
    psi = np.zeros(N)
    for i in range(N):
        psi[i] = g[i] - conv(psi, i)          # Volterra explicito (celda i excluida: peso ~ h^{1/4} pequeno)
    for tt in [0.001, 0.01, 0.1, 0.5, 1.0]:
        i = min(N - 1, int(round(tt / h)) - 1)
        print(f"    t = {t[i]:6.3f}: psi = {psi[i]:8.4f}   psi/t^(1/4) = {psi[i]/t[i]**0.25:7.4f}   (b0(t) = {b0[i]:.3f})")
    print("    -> psi(t) ~ a t^{1/4} -> 0 con b0(0) = 1: la 'paradoja' psi(0) = 0 es propiedad de la ecuacion fraccionaria.\n")

    print("(d) Signo de la inversa: (I + B)^{-1} = sum (-B)^j alterna. Ejemplo con B = matriz de Volterra positiva 3x3:")
    B = np.array([[0, 0, 0], [0.9, 0, 0], [0.9, 0.9, 0]], float)
    z = np.linalg.solve(np.eye(3) + B, np.array([1.0, 0.0, 0.0]))     # (I+B) z = e1 >= 0
    print("    (I+B) z = (1,0,0) >= 0  pero  z =", np.round(z, 3), " tiene componente negativa.")
    print("    (I-B)^{-1}(1,0,0) =", np.round(np.linalg.solve(np.eye(3) - B, np.array([1.0, 0, 0])), 3), " >= 0 (este es el caso de Remark 3.1).")
