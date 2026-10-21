"""
Control positivo historico LEBESGUE-1905: proyeccion vs interseccion decreciente de conjuntos.

Lebesgue (1905) uso  pi( ∩_n A_n ) = ∩_n pi(A_n )  para una sucesion decreciente A_1 ⊇ A_2 ⊇ ...
La inclusion  pi(∩ A_n) ⊆ ∩ pi(A_n)  siempre vale. La igualdad NO, salvo certificado (secciones
compactas, o mas generalmente un argumento de compacidad que impida que los testigos "escapen").

ENTRADA A (con certificado): A_n = {(x,y): 0<=x<=1, n*x <= y <= M}, secciones verticales compactas.
ENTRADA B (sin certificado): A_n = {(x,y): 0<=x<=1, y >= n*x}, secciones verticales no acotadas.

En ambas, A_n es decreciente en n y pi es la proyeccion (x,y) -> x.
Se mide la medida de Lebesgue (longitud) de  pi(∩_{n<=N} A_n)  y de  ∩_{n<=N} pi(A_n)  para N creciente.
"""
from fractions import Fraction as F

M = F(1)          # cota de las secciones en la entrada A

def proj_A(n):                       # pi(A_n) para la entrada A: {x : existe y en [n x, M]} = [0, M/n]
    return (F(0), M / n)

def proj_B(n):                       # pi(A_n) para la entrada B: {x : existe y >= n x} = [0, 1]
    return (F(0), F(1))

def inter_proj(proj, N):             # ∩_{n<=N} pi(A_n), intervalos anidados [0, r_N]
    lo, hi = F(0), F(10)**9
    for n in range(1, N+1):
        a, b = proj(n); lo, hi = max(lo, a), min(hi, b)
    return (lo, hi)

def proj_inter_A(N):                 # pi(∩_{n<=N} A_n): x tal que N x <= M  ->  [0, M/N]  (secciones compactas: coincide)
    return (F(0), M / N)

def proj_inter_B(N):                 # pi(∩_{n<=N} A_n): x tal que existe y >= N x  ->  [0, 1] para N finito
    return (F(0), F(1))

def length(iv): return iv[1] - iv[0]

if __name__ == "__main__":
    print("ENTRADA A (secciones compactas, certificado = compacidad)")
    print(f"{'N':>6} {'|pi(∩A_n)|':>12} {'|∩pi(A_n)|':>12}")
    for N in [1, 10, 100, 1000, 10**6]:
        print(f"{N:>6} {float(length(proj_inter_A(N))):>12.6f} {float(length(inter_proj(proj_A, N))):>12.6f}")
    print("limite N->inf: ∩A_n = {(0,y): 0<=y<=M},  pi(∩A_n) = {0}, medida 0;  ∩pi(A_n) = {0}, medida 0.  IGUALES.\n")

    print("ENTRADA B (secciones no acotadas, sin certificado)")
    print(f"{'N':>6} {'|pi(∩A_n)|':>12} {'|∩pi(A_n)|':>12}")
    for N in [1, 10, 100, 1000, 10**6]:
        print(f"{N:>6} {float(length(proj_inter_B(N))):>12.6f} {float(length(inter_proj(proj_B, N))):>12.6f}")
    print("limite N->inf: ∩A_n = {(0,y): y>=0},  pi(∩A_n) = {0}, medida 0;  ∩pi(A_n) = [0,1], medida 1.  DISTINTOS.")
    print("A cada N finito las dos medidas coinciden (1 y 1); la igualdad se pierde exactamente en el paso al limite.")
    print("Estructura distinguida: cada x>0 fijo tiene testigos y_N = N x que escapan a infinito; x = 0 es el unico punto cuyo testigo no escapa.")
