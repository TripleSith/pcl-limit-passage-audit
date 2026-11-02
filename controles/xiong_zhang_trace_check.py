"""
Verificacion independiente del paso (2.55) de Xiong-Zhang, arXiv:2507.03881v1 (lineas 874-888).

El paso: "Let k -> inf ... int_{B(y0,1)} |u(y,0)|^{3/2} dy = 0", que descansa en
    || v(.,0) ||_{L^{p1}_{x3} L^{p2}_{xh} (B(x0 + r_k y0, r_k))}  -> 0   cuando r_k -> 0,
es decir, en la continuidad absoluta de la norma anisotropa sobre cilindros que se contraen.

Hecho: para p1 < inf (y p2 < inf) esto vale por convergencia dominada (la norma es una integral).
Para p1 = inf (el caso destacado del paper, Remark 1.7) la norma es un supremo en x3 y NO vale:
    perfil  v(xh, x3) = f(xh/|x3|) / |x3|  (|x3| < 1),  f en L^2(R^2),
cumple  ||v(.,x3)||_{L^2(R^2)} = ||f||_{L^2}  para todo x3 (cambio de variable z = xh/|x3|),
luego v in L^inf_{x3} L^2_{xh} y v in L^2(R^3) (integrando en |x3|<1). Y sobre el cilindro D_r x (-r, r):
    sup_{|x3|<r} ||v(.,x3)||_{L^2(D_r)} >= ||f||_{L^2(D_1)} > 0   para todo r,
porque en |x3| <= r el disco D_r contiene la imagen de D_1.

Aqui se calcula numericamente, con f = indicador del disco unidad, la cantidad
    N_p1(r) = ( int_{|x3|<r} ( int_{D_r} |v|^{p2} dxh )^{p1/p2} dx3 )^{1/p1}
para p1 = inf (p2 = 2), p1 = 3 (p2 = 3) y p1 = 4 (p2 = 8/3), con 1/p1 + 2/p2 = 1.
Por invariancia de escala N_p1(r) es constante en r para los tres pares; la diferencia esta en si el
perfil pertenece al espacio: ||v(.,x3)||_{L^{p2}} = |x3|^{-1/p1} ||f||_{p2}, integrable en x3 con
exponente p1 solo si p1 = inf. Con p1 < inf el perfil NO esta en el espacio (esta en el debil), y para
las funciones que si estan, la norma sobre cilindros que se contraen tiende a 0 por convergencia
dominada. Es exactamente la distincion L^3 (ESS 2003) / L^{3,inf} (abierto).
"""
from math import pi, inf

def norm_slice(x3, r, p2):
    # int_{D_r} |v(xh, x3)|^{p2} dxh con v = 1_{|xh| < |x3|} / |x3|  (f = indicador de D_1)
    # = |x3|^{-p2} * area(D_r ∩ D_{|x3|}) = |x3|^{-p2} * pi * min(r, |x3|)^2
    a = abs(x3)
    if a == 0:
        return 0.0
    return a ** (-p2) * pi * min(r, a) ** 2

def N(r, p1, p2, n=20000):
    if p1 == inf:
        # sup en x3 de (int |v|^{p2} dxh)^{1/p2}
        return max(norm_slice((i + 0.5) * r / n, r, p2) ** (1.0 / p2) for i in range(n))
    # integral en x3 de ( ... )^{p1/p2}, trapecio en (0, r) por simetria
    h = r / n
    s = sum(norm_slice((i + 0.5) * h, r, p2) ** (p1 / p2) for i in range(n)) * h
    return (2 * s) ** (1.0 / p1)

if __name__ == "__main__":
    print("Norma anisotropa de v(.,0) sobre el cilindro D_r x (-r,r), perfil f(xh/|x3|)/|x3|, f = 1_{D_1}")
    print(f"{'r':>10}{'p1=inf,p2=2':>16}{'p1=3,p2=3':>14}{'p1=4,p2=8/3':>14}")
    for r in [1.0, 0.1, 0.01, 0.001, 1e-4]:
        print(f"{r:>10.0e}{N(r, inf, 2):>16.4f}{N(r, 3, 3):>14.4f}{N(r, 4, 8/3):>14.4f}")
    print()
    print("Norma global del perfil en D_1 x (-1,1):")
    print("  p1 = inf, p2 = 2 : sup_x3 ||v(.,x3)||_2 = sqrt(pi) =", round(pi ** 0.5, 6), "(finita); ||v||_{L^2(R^3)}^2 = 2 pi (finita)")
    for p1, p2 in [(3, 3.0), (4, 8/3)]:
        print(f"  p1 = {p1}, p2 = {p2:.3g}: ||v(.,x3)||_{{p2}} = c |x3|^(-1/{p1})  =>  int_{{|x3|<1}} |x3|^-1 dx3 = INFINITA: el perfil no esta en el espacio")
    print("=> La constancia de N(r) es invariancia de escala. Con p1 = inf el perfil pertenece al espacio y la norma sobre")
    print("   cilindros que se contraen NO tiende a 0 (vale ||f||_{L^2} para todo r). Con p1 < inf, toda funcion del espacio")
    print("   tiene norma -> 0 sobre cilindros que se contraen (convergencia dominada). El paso (2.55) carece de certificado")
    print("   exactamente en el caso p1 = inf que el texto destaca (Remark 1.7).")
