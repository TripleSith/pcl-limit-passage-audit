# -*- coding: utf-8 -*-
"""CMZ-2024 (arXiv:2410.22920v3), p.13: signo de la constante C_0 = c^c_{0,0}(0,1).
El texto reduce a  L := lim_N int_{R^2} h1/|h|^2 sin(h1+h2) g(|h|/N) dh > 0.
Reduccion exacta en polares: h = R(cos A, sin A); h1+h2 = sqrt2 R sin(A+pi/4);
int_0^{2pi} cos A sin(sqrt2 R sin(A+pi/4)) dA = (2pi/sqrt2) J_1(sqrt2 R).
Luego L = (2pi/sqrt2) int_0^inf J_1(sqrt2 R) g(R/N) dR -> (2pi/sqrt2)(1/sqrt2) = pi.
Se comprueba (1) la identidad angular, (2) el limite con un cutoff g suave, (3) la
integracion por partes de p.13: int h1/|h|^2 sin(h1+h2) g = -2 int h1h2/|h|^4 cos(h1+h2) g + borde,
es decir, el signo correcto es "-2 ... cos", no "+2 ... sin" como esta impreso.
"""
import numpy as np
from scipy import integrate, special

def g(s):  # cutoff suave: 1 en [0,1], 0 en [2,inf)
    s = np.asarray(s, float)
    out = np.ones_like(s); m = (s > 1) & (s < 2); t = s[m] - 1
    out[m] = np.exp(-1/(1-t)) / (np.exp(-1/(1-t)) + np.exp(-1/t)); out[s >= 2] = 0
    return out

# (1) identidad angular en algunos R
for R in (0.7, 3.1, 11.0):
    ang = integrate.quad(lambda A: np.cos(A)*np.sin(np.sqrt(2)*R*np.sin(A+np.pi/4)), 0, 2*np.pi, limit=400)[0]
    print(f"R={R:5.2f}  angular={ang:+.6f}  (2pi/sqrt2)J1(sqrt2 R)={2*np.pi/np.sqrt(2)*special.j1(np.sqrt(2)*R):+.6f}")

# (2) limite N -> inf de L_N = (2pi/sqrt2) int J1(sqrt2 R) g(R/N) dR
for N in (5, 20, 80, 320, 1280):
    val = integrate.quad(lambda R: special.j1(np.sqrt(2)*R)*g(R/N), 0, 2*N, limit=2000)[0] * 2*np.pi/np.sqrt(2)
    print(f"N={N:5d}  L_N={val:+.6f}   (pi={np.pi:.6f})")

# (3) signo de la integral 'on the other hand': M_N := int h1h2/|h|^4 cos(h1+h2) g  (polares)
#     angular: int cosA sinA cos(sqrt2 R sin(A+pi/4)) dA = -pi J_2(sqrt2 R)  (comprobado abajo)
for R in (0.7, 3.1):
    ang = integrate.quad(lambda A: np.cos(A)*np.sin(A)*np.cos(np.sqrt(2)*R*np.sin(A+np.pi/4)), 0, 2*np.pi, limit=400)[0]
    print(f"R={R:5.2f}  angular2={ang:+.6f}  -pi J2(sqrt2 R)={-np.pi*special.jv(2,np.sqrt(2)*R):+.6f}")
for N in (20, 320, 1280):
    M = integrate.quad(lambda R: -np.pi*special.jv(2,np.sqrt(2)*R)/R*g(R/N), 1e-9, 2*N, limit=2000)[0]
    print(f"N={N:5d}  M_N={M:+.6f}   -2*M_N={-2*M:+.6f}")
# Frullani por el camino del texto: 2 int_0^{pi/2} sinA cosA ln(|sinA-cosA|/(sinA+cosA)) dA
F = integrate.quad(lambda A: 2*np.sin(A)*np.cos(A)*np.log(abs(np.sin(A)-np.cos(A))/(np.sin(A)+np.cos(A))), 0, np.pi/2, points=[np.pi/4], limit=400)[0]
print(f"Frullani (texto, con valor absoluto): {F:+.6f}  = -pi/2? {-np.pi/2:+.6f}")
print("Conclusion: L = pi > 0 = -2*M; el texto imprime '+2 h1h2/|h|^4 sin' donde va '-2 h1h2/|h|^4 cos';")
print("la conclusion C_0 > 0 es correcta; la errata de signo y de sin/cos es intermedia.")
