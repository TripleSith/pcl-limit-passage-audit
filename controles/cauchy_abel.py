"""
Control positivo historico del Procedimiento de Control de Limites.

Enunciado de Cauchy (Cours d'analyse, 1821, cap. VI, teorema I): la suma de una serie convergente
de funciones continuas es continua.
Contraejemplo de Abel (1826):  f(x) = sum_{n>=1} (-1)^{n+1} sin(n x)/n = x/2  en (-pi, pi),
extendida 2pi-periodica: salta en x = pi de +pi/2 a -pi/2.  Cada suma parcial S_N es continua.

ENTRADA A (con certificado):  g(x) = sum_{n>=1} sin(n x)/n^2.  Converge uniformemente por el
   criterio M de Weierstrass (|sin(nx)/n^2| <= 1/n^2, sumable). El limite es continuo.
ENTRADA B (sin certificado):  la serie de Abel. Converge en cada punto, pero no uniformemente.

Lo que se mide, en la estructura distinguida x = pi (el punto de salto):
  1. convergencia puntual en x = pi - delta para delta fijo   (lo que Cauchy usaba)
  2. sup_x |S_N(x) - f(x)|                                    (lo que el certificado exige)
  3. la trayectoria diagonal x_N = pi - pi/N                   (el punto "recuerda" a N)
"""
import math

def S_abel(N, x):
    return sum((-1)**(n+1) * math.sin(n*x)/n for n in range(1, N+1))

def f_abel(x):                      # limite puntual, 2pi-periodico, valor x/2 en (-pi,pi)
    y = (x + math.pi) % (2*math.pi) - math.pi
    return y/2

def S_w(N, x):
    return sum(math.sin(n*x)/(n*n) for n in range(1, N+1))

def g_w(x):                         # limite de la entrada A (valor de referencia con N grande)
    return S_w(200000, x)

def sup_err(S, f, N, pts=2000):
    # malla gruesa en (-pi, pi) mas una malla fina cerca del salto x = pi, refinada con N
    xs = [ -math.pi + 2*math.pi*k/pts for k in range(1, pts) ]
    xs += [ math.pi - math.pi*k/(8*N) for k in range(1, 80) ]
    xs += [ -math.pi + math.pi*k/(8*N) for k in range(1, 80) ]
    xs += [ math.pi - math.pi*k/(800*N) for k in range(1, 80) ]
    return max(abs(S(N, x) - f(x)) for x in xs)

def fmt(v): return f"{v:10.5f}"

if __name__ == "__main__":
    Ns = [10, 50, 200, 1000, 5000]
    print("ENTRADA A: sum sin(nx)/n^2  (certificado: criterio M de Weierstrass)")
    print(f"{'N':>6} {'S_N(pi-0.1)':>12} {'sup|S_N-g|':>12} {'S_N(pi-pi/N)':>14}")
    for N in Ns:
        print(f"{N:>6} {fmt(S_w(N, math.pi-0.1))} {fmt(sup_err(S_w, g_w, N, 800))} {fmt(S_w(N, math.pi-math.pi/N))}")
    print(f"limite g(pi-0.1) = {fmt(g_w(math.pi-0.1))};  g(pi) = {fmt(g_w(math.pi))}  (continuo en pi)\n")

    print("ENTRADA B: serie de Abel  (sin certificado: convergencia solo puntual)")
    print(f"{'N':>6} {'S_N(pi-0.1)':>12} {'sup|S_N-f|':>12} {'S_N(pi-pi/N)':>14} {'S_N(pi)':>10}")
    for N in Ns:
        print(f"{N:>6} {fmt(S_abel(N, math.pi-0.1))} {fmt(sup_err(S_abel, f_abel, N))} {fmt(S_abel(N, math.pi-math.pi/N))} {fmt(S_abel(N, math.pi))}")
    Si_pi = 1.851937051982466   # integral seno Si(pi)
    print(f"limite f(pi-0.1) = {fmt(f_abel(math.pi-0.1))};  f(pi^-) = {fmt(math.pi/2)};  f(pi) = 0;  f(pi^+) = {fmt(-math.pi/2)}")
    print(f"prediccion diagonal (Gibbs): S_N(pi-pi/N) -> Si(pi) = {fmt(Si_pi)}  >  pi/2 = {fmt(math.pi/2)}")
    print(f"prediccion sup:              sup|S_N-f| >= pi/2 - o(1) = {fmt(math.pi/2)} para todo N (S_N(pi)=0, f(pi^-)=pi/2, S_N continua)")
    print(f"                             el sobrepaso de Gibbs, Si(pi) - pi/2 = {fmt(Si_pi - math.pi/2)}, es el segundo efecto, por encima de f")
