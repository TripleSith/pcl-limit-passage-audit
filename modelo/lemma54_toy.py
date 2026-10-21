"""
Modelo minimo del Lemma 5.4 (suma con cutoffs de orden creciente).

Correcciones de etapa j:   Z_j(q) = c_j * q^{g_j} * cos(q^{-mu_j}),   c_j = 2^{-j},  g_j = j.
La fase rapida q^{-mu_j} hace que cada derivada cueste una potencia q^{-(mu_j+1)}:
    |Z_j^{(m)}| <= C_{j,m} * q^{g_j - m(mu_j+1)}.

CASO A (entrada separable, hipotesis (5.30) del manuscrito):  mu_j = 1 para todo j.
    perdida por derivada lambda_m = 2m, independiente de j.
CASO B (entrada NO separable):  mu_j = j^2/100.
    perdida por derivada lambda_{j,m} = m(j^2/100 + 1), crece con la etapa.

Suma con cutoffs:  U(q) = sum_j chi(a_j q) Z_j(q),  a_j = 2^j,  chi = 1 en [0,1/2], 0 en [1,oo).
Evaluamos en q_k = 2^{-k}: entonces a_j q_k = 2^{j-k}, y chi vale exactamente 1 para j <= k-1
y 0 para j >= k, con todas las derivadas del cutoff nulas en esos puntos.
Por tanto en q_k estan activas exactamente las etapas 1..k-1 (limite diagonal: q -> 0, J(q) -> oo).

Salida que mide el Lemma 5.4, ecuacion (5.35): la cola mas alla de una etapa fija J,
    T_{m,J}(q) = sum_{j > J, activas} Z_j^{(m)}(q),
debe tender a 0 cuando q -> 0 para cada m fijo y J suficientemente grande.
"""
from mpmath import mp, mpf, cos, sin, power

mp.dps = 1200   # precision suficiente para cos(2^{k*mu}) con k<=70, mu<=49

def Z_derivs(q, c, g, mu):
    """Devuelve (Z, Z', Z'') en forma cerrada."""
    th = power(q, -mu)
    C, S = cos(th), sin(th)
    Z0 = c * power(q, g) * C
    Z1 = c * (g * power(q, g-1) * C + mu * power(q, g-mu-1) * S)
    Z2 = c * (g*(g-1) * power(q, g-2) * C
              + mu*(2*g-mu-1) * power(q, g-mu-2) * S
              - mu*mu * power(q, g-2*mu-2) * C)
    return Z0, Z1, Z2

def tail(k, J, mu_of_j):
    """Cola de las etapas J < j <= k-1 en q_k = 2^{-k}, ordenes m = 0,1,2."""
    q = mpf(2) ** (-k)
    tot = [mpf(0)]*3
    for j in range(J+1, k):
        c = mpf(2) ** (-j)
        Zs = Z_derivs(q, c, mpf(j), mpf(mu_of_j(j)))
        for m in range(3):
            tot[m] += Zs[m]
    return tot

def fmt(x):
    ax = abs(x)
    if ax == 0: return "0"
    e = int(mp.floor(mp.log10(ax)))
    return f"{float(ax/mpf(10)**e):.2f}e{e:+d}"

def check_closed_form():
    """Verifica Z', Z'' contra diferencias finitas en un punto no extremo."""
    from mpmath import diff
    c, g, mu, q = mpf('0.5'), mpf(3), mpf('1.7'), mpf('0.3')
    f = lambda x: c * x**g * cos(x**(-mu))
    Z0, Z1, Z2 = Z_derivs(q, c, g, mu)
    assert abs(Z1 - diff(f, q, 1)) < mpf(10)**(-30)
    assert abs(Z2 - diff(f, q, 2)) < mpf(10)**(-30)

if __name__ == "__main__":
    check_closed_form()
    J = 10
    casos = {"A (mu_j = 1, separable)": lambda j: 1,
             "B (mu_j = j^2/100, no separable)": lambda j: mpf(j)**2/100}
    print(f"Cola T_(m,J) mas alla de la etapa J={J}, evaluada en q_k = 2^-k (etapas activas: 1..k-1)")
    for nombre, mu in casos.items():
        print("\nCASO", nombre)
        print(f"{'k':>3} {'q_k':>10} {'|T_0|':>12} {'|T_1|':>12} {'|T_2|':>12}   exponente minimo g_j - 2(mu_j+1) en la cola")
        for k in [12, 15, 20, 30, 40, 48, 50, 55, 60, 70]:
            t = tail(k, J, mu)
            emin = min(j - 2*(mu(j)+1) for j in range(J+1, k))
            print(f"{k:>3} {'2^-'+str(k):>10} {fmt(t[0]):>12} {fmt(t[1]):>12} {fmt(t[2]):>12}   {float(emin):+.2f}")

# ---- Verificacion numerica de la Proposicion D (teorema/obstruccion-cuasianalitica.md) ----
def prop_D(kmax=12):
    print("\nProposicion D: U(q_k) - (1/(1-q_k) - 1) = -q_k^k/(1-q_k), q_k = 2^-k")
    for k in range(2, kmax+1):
        q = mpf(2)**(-k)
        U = sum(q**j for j in range(1, k))   # cutoffs valen exactamente 1 (j<k) o 0 (j>=k)
        dif = U - (1/(1-q) - 1)
        print("k=%2d  diferencia=%10s   predicho=%10s" % (k, fmt(dif), fmt(-q**k/(1-q))))

if __name__ == "__main__":
    prop_D()
