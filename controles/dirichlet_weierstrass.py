"""
Control positivo historico DIRICHLET-1857: el "principio de Dirichlet".

Afirmacion (Riemann 1851/1857): el infimo de un funcional de energia no negativo sobre una clase
admisible se alcanza. Contraejemplo (Weierstrass 1870):

    J(u) = ∫_{-1}^{1} (x u'(x))^2 dx,   u continua a trozos C^1,  u(-1) = -1,  u(1) = 1.

inf J = 0 (sucesion minimizante u_n(x) = arctan(n x)/arctan(n)), pero ninguna u admisible tiene
J(u) = 0: J(u)=0 obliga u' = 0 en x != 0, luego u constante en cada lado, y la continuidad en 0
contradice u(-1) = -1, u(1) = 1. El limite puntual de u_n es sign(x), que no es admisible.

ENTRADA A (con certificado): I(u) = ∫_{-1}^{1} u'(x)^2 dx con las mismas condiciones. Coercivo en
H^1, semicontinuo inferiormente para la convergencia debil: el minimo se alcanza en u(x) = x, con I = 2.
ENTRADA B (sin certificado): J de Weierstrass. El peso x^2 se anula en la estructura distinguida x = 0.

Se mide, a lo largo de la sucesion minimizante u_n:
  energia J(u_n) o I(u_n);   pendiente maxima |u_n'(0)| (mide si el limite sigue siendo admisible);
  distancia L^2 de u_n al limite puntual.
"""
from mpmath import mp, mpf, atan, quad, pi, sqrt

mp.dps = 30

def u_n(n):
    a = atan(mpf(n))
    return (lambda x: atan(n*x)/a), (lambda x: (n/(1 + (n*x)**2))/a)   # u_n, u_n'

def J(n):                     # Weierstrass
    u, du = u_n(n)
    return quad(lambda x: (x*du(x))**2, [-1, 0, 1])

def I(n):                     # Dirichlet clasico
    u, du = u_n(n)
    return quad(lambda x: du(x)**2, [-1, 0, 1])

def dist_L2_to_sign(n):
    u, du = u_n(n)
    return sqrt(quad(lambda x: (u(x) - (1 if x > 0 else -1))**2, [-1, 0, 1]))

if __name__ == "__main__":
    print("Sucesion minimizante u_n(x) = arctan(n x)/arctan(n), u_n(±1) = ±1, admisible para todo n.\n")
    print("ENTRADA A: I(u) = ∫ u'^2  (certificado: coercividad + semicontinuidad debil en H^1). Minimo = 2 en u = x.")
    print(f"{'n':>8} {'I(u_n)':>12} {'|u_n(0)|':>12}")
    for n in [1, 10, 100, 1000, 10000]:
        u, du = u_n(n)
        print(f"{n:>8} {float(I(n)):>12.5f} {float(du(0)):>12.3f}")
    print("I(u_n) crece: u_n NO es minimizante para I; el minimizador u = x existe y es admisible.\n")

    print("ENTRADA B: J(u) = ∫ (x u')^2  (Weierstrass; sin certificado: el peso se anula en x = 0)")
    print(f"{'n':>8} {'J(u_n)':>12} {'|u_n(0)|':>12} {'||u_n - sign||_L2':>18}")
    for n in [1, 10, 100, 1000, 10000]:
        u, du = u_n(n)
        print(f"{n:>8} {float(J(n)):>12.6f} {float(du(0)):>12.3f} {float(dist_L2_to_sign(n)):>18.6f}")
    print("J(u_n) -> 0 = inf J, pero |u_n'(0)| -> infinito y u_n -> sign(x), que no es admisible.")
    print("El infimo no se alcanza: la propiedad 'estar en la clase admisible' se pierde en el limite,")
    print("exactamente en la estructura distinguida x = 0, donde el peso x^2 no ve la pendiente.")
