from rsa_tools import *

"""
    _summary_
    Mise en place des fonction de rsa et une application via la fonction rsa_demo
"""


def decode_rsa(n: int, p: int, e: int, m: int):
    """
    Dechiffre le message m grâce au système rsa.
    Args:
        n(int): Un entier naturel premier, distinct de p
        p(int): Un entier naturel premier, distinct de n
        e(int): Un entier strictement positif, premier avec phi(N)
        m(int): Un entier correspondant au mot à déchiffer

    Returns:
        int: Le message déchiffré par le rsa

    """
    assert est_premier(n) and est_premier(p), "n et p doivent être premier"
    assert n != p, "n et p doivent être distinct"
    assert e > 0, "e doit être strictement positif"

    N = n * p
    assert m < N, "M doit être inférieur à N"

    phi_N = indicatrice_euler_decompositon(N)

    d = inverse_modulaire(e, phi_N)
    print("d :", d)

    message_decode = exponentiation_modulaire(m, N, d)

    return message_decode


def code_rsa(N: int, e: int, m: int):
    """
    Chiffre le message m grâce au système rsa.
    Args:
        N(int): Un entier naturel, produit de n et p
        e(int): Un entier strictement positif, premier avec phi(N)
        m(int): Un entier correspondant au mot à chiffer, premier avec N et inférieur à N

    Returns:
        int: Le message chiffré par le rsa

    """
    assert e > 0, "e doit être strictement positif"
    assert m < N, "m doit être inférieur à N"

    message_code = exponentiation_modulaire(m, N, e)

    return message_code


def rsa_demo(n: int, p: int, e: int, m: int):
    print("La clef secrète est n:", n, "et p:", p)
    print("La clef publique est N:", n * p, "et e:", e)

    c1 = code_rsa(n * p, e, m)
    print("Le message codé est :", c1)

    c2 = decode_rsa(n, p, e, c1)
    print("Le message décodé est :", c2)
    return m == c2


#print(rsa_demo(103, 109, 7, 10331))

print(decode_rsa(103, 109, 7, 7166))
