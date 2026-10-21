"""
Verificacion del hecho que sostiene la objecion a Li, arXiv:0807.0090v1, linea 1847:
   "We extend h to a function on A by defining h(xi) = 0 for xi not in J."
Luego se intercambian integrales sobre A (adeles) usando esa h (7.13)-(7.14), y se calcula una traza.

Hecho: el grupo de ideles J tiene medida de Haar cero dentro de los adeles A (para k = Q).
Argumento: J = union creciente sobre conjuntos finitos S de primos de
   J_S = { x in A : x_p in Z_p^x para p not in S, x_v != 0 para v in S }.
La medida de { x_p in Z_p^x para todo p not in S } es prod_{p not in S} (1 - 1/p) = 0
(porque sum 1/p diverge). Union numerable de conjuntos nulos => medida(J) = 0.
Por tanto h extendida por cero es cero casi por doquier en A: su integral contra cualquier
funcion, su transformada de Fourier y toda traza calculada "sobre A" con ella son cero.

Este script solo comprueba numericamente que prod_{p<=N} (1 - 1/p) -> 0 (Mertens: ~ e^{-gamma}/log N).
"""
from math import log, exp

def primes_upto(n):
    s = bytearray([1]) * (n + 1); s[0] = s[1] = 0
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            s[i*i::i] = bytearray(len(s[i*i::i]))
    return [i for i in range(n + 1) if s[i]]

if __name__ == "__main__":
    gamma = 0.5772156649
    print(f"{'N':>10}{'prod_{p<=N}(1-1/p)':>22}{'e^-gamma/log N':>18}")
    for N in [10, 100, 1000, 10**4, 10**5, 10**6]:
        P = 1.0
        for p in primes_upto(N):
            P *= (1 - 1 / p)
        print(f"{N:>10}{P:>22.6f}{exp(-gamma)/log(N):>18.6f}")
    print("\nEl producto tiende a 0 (como 1/log N): la medida de {x_p unidad para todo p} es 0, y J es union")
    print("numerable de trasladados/variantes de ese conjunto => medida(J) = 0 en A. La extension por cero de h")
    print("es nula c.p.d. y no puede sostener las integrales sobre A de (7.13)-(7.14).")
