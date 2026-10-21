"""
Control positivo historico AMPERE-1806: "toda funcion continua es derivable salvo en puntos aislados".

El argumento de Ampere (y la creencia general hasta 1872) toma el limite del cociente incremental
(f(x+h)-f(x))/h cuando h -> 0 como si existiera, salvo en puntos excepcionales aislados.
Contraejemplo (Weierstrass 1872):  W(x) = sum_{n>=0} a^n cos(b^n pi x),  0<a<1, ab > 1 + 3pi/2.
Continua (serie uniformemente convergente: certificado de Weierstrass para la CONTINUIDAD) y no
derivable en ningun punto.

ENTRADA A (con certificado): f(x) = sum a^n cos(b^n pi x) con ab < 1: la serie de las derivadas
   converge uniformemente (criterio M con (ab)^n), y ese es el certificado para derivar termino a termino.
ENTRADA B (sin certificado): Weierstrass con a = 1/2, b = 13 (ab = 6.5 > 1 + 3pi/2 = 5.71).
   La serie de derivadas diverge; nada garantiza el limite del cociente incremental.

Se mide, en un punto x0 generico, el cociente incremental D_h = (f(x0+h)-f(x0))/h para h = b^{-m}
(escala natural de la serie) y su oscilacion entre escalas consecutivas.
"""
from mpmath import mp, mpf, cos, pi, nsum, inf

mp.dps = 40

def make(a, b, N=60):
    a, b = mpf(a), mpf(b)
    f = lambda x: sum(a**n * cos(b**n * pi * x) for n in range(N))
    return f, a, b

def quotients(f, b, x0, ms):
    out = []
    for m in ms:
        h = b**(-m)
        out.append((m, (f(x0 + h) - f(x0)) / h))
    return out

if __name__ == "__main__":
    x0 = mpf('0.3141')
    ms = [2, 4, 6, 8, 10, 12, 14]

    print("ENTRADA A: a = 1/2, b = 1.5 (ab = 0.75 < 1): serie de derivadas uniformemente convergente")
    fA, a, b = make('0.5', '1.5', N=200)
    dA = -sum(a**n * b**n * pi * mp.sin(b**n * pi * x0) for n in range(200))
    print(f"{'m':>4} {'h=b^-m':>14} {'D_h':>14}   derivada exacta (serie de derivadas) = {float(dA):.6f}")
    for m, q in quotients(fA, b, x0, [2, 5, 10, 20, 30, 40]):
        print(f"{m:>4} {float(b**(-m)):>14.3e} {float(q):>14.6f}")
    print("D_h converge a la derivada: el certificado (criterio M para la serie derivada) permite derivar.\n")

    print("ENTRADA B: Weierstrass a = 1/2, b = 13 (ab = 6.5): sin certificado")
    fB, a, b = make('0.5', '13', N=40)
    print(f"{'m':>4} {'h=b^-m':>14} {'D_h':>14} {'D_h - D_(h/b)':>16}")
    prev = None
    for m, q in quotients(fB, b, x0, ms):
        print(f"{m:>4} {float(b**(-m)):>14.3e} {float(q):>14.4f} {('' if prev is None else f'{float(q-prev):>16.4f}')}")
        prev = q
    print("D_h no se estabiliza: oscila con amplitud del orden de (ab)^m -> infinito. El limite no existe.")
    print("La propiedad 'el cociente incremental converge' se pierde en el limite h -> 0; el punto x0 es")
    print("generico: ocurre en TODO x, no en puntos aislados. La serie de derivadas diverge: es el")
    print("certificado que falta, y es exactamente el que la entrada A si tiene.")
