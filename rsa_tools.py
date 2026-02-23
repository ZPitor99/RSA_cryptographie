import math

"""
    _summary_
    Ensemble de fonctions pour les outils de base de la cryptographie RSA
"""

def est_premier(n: int):
    """
    Vérifie si le nombre n est premier
    Args:
        n(int): Le nombre entier à tester

    Returns:
        bool: ``True`` si le nombre est premier, ``False`` sinon

    """
    assert n > 0
    for i in range(2, n):
        if n % i == 0:
            return False
    return True


def decomposition_primaire(n: int):
    """
    Décompose un nombre entier en facteurs premiers
    Args:
        n(int): Le nombre entier à décomposer

    Returns:
        list[int]: Liste des facteurs premiers de n

    """
    if est_premier(n):
        return [n]

    l_premier = [i for i in range(2, n + 1) if est_premier(i)]

    decomposition_p = []
    for premier in l_premier:
        # Ajout et retranchement si le nombre premier est diviseur
        while n % premier == 0:
            n = n // premier
            decomposition_p.append(premier)

    # Si n'est premier → pas de decomposition → renvoie n
    return decomposition_p


def regroupement_puissance(l: list[int]):
    """
    Regroupe les facteurs premiers par valeur et compte leurs occurrences
    Args:
        l(list[int]): Liste des facteurs premiers

    Returns:
        list[tuple[int, int]]: Liste de tuples (facteur, puissance)

    """
    assert len(l) > 0, "liste de facteurs premiers non vide"
    
    if len(l) == 1:
        return [(l[0], 1)]

    l.sort()
    result = []

    courant = l[0]
    nb_consecutif = 1

    for i in range(1, len(l)):
        if l[i] == courant:
            nb_consecutif += 1
        else:
            result.append((courant, nb_consecutif))
            courant = l[i]
            nb_consecutif = 1
    result.append((courant, nb_consecutif))
    return result


def indicatrice_euler(t: tuple[int, int]):
    """
    Calcule la valeur de la fonction indicatrice d'Euler pour un couple (facteur premier, puissance)
    Args:
        t(tuple[int, int]): Tuple (nombre premier, puissance)

    Returns:
        int: Valeur de φ(p^k) = p^k - p^(k-1)

    """
    assert (t[1] > 0), "puissance non valide"
    return t[0] ** t[1] - t[0] ** (t[1] - 1)


def indicatrice_euler_decompositon(n: int):
    """
    Calcule l'indicatrice d'Euler φ(n) en utilisant la décomposition primaire
    Args:
        n(int): Le nombre entier dont calculer φ(n)

    Returns:
        int: Valeur de φ(n), l'ordre du groupe multiplicatif modulo n

    """
    decompo = decomposition_primaire(n)
    grps = regroupement_puissance(decompo)
    total = 1

    # Pour chaque couple (val, pow) de la décomposition,
    # On cumule de manière multiplicative phi du couple
    for elem in grps:
        total *= indicatrice_euler(elem)
    print("\u03C6 :", total)
    return total


def bezout(a: int, b: int):
    """
    Calcule les coefficients de Bézout selon l'algorithme d'Euclide étendu
    Args:
        a(int): Premier nombre entier
        b(int): Deuxième nombre entier

    Returns:
        tuple[int, int, int]: Tuple (pgcd, x, y) tel que a*x + b*y = pgcd

    """
    xa, ya, xb, yb = 1, 0, 0, 1
    while b != 0:
        q = a // b
        a, xa, ya, b, xb, yb = b, xb, yb, a - q * b, xa - q * xb, ya - q * yb

    if a < 0:
        return -a, -xa, -ya
    else:
        return a, xa, ya


def inverse_modulaire(a: int, b: int):
    """
    Calcule l'inverse modulaire de a modulo b
    Args:
        a(int): Le nombre dont calculer l'inverse
        b(int): Le modulo

    Returns:
        int: L'inverse modulaire de a modulo b

    """
    # Utilisation de bezout
    retour_bezout = bezout(a, b)[1]

    # Mise à un nombre positif
    if retour_bezout <= 0:
        retour_bezout = retour_bezout + b

    # Vérification
    assert 0 <= retour_bezout < b, "Erreur inverse modulaire"

    return retour_bezout


def exponentiation_modulaire(m: int, n: int, e: int):
    """
    Calcule m^e modulo n de manière efficace en binaire
    Args:
        m(int): La base
        n(int): Le modulo
        e(int): L'exposant

    Returns:
        int: Valeur de m^e modulo n

    """
    assert n != 0 and n != 0 and e != 0, "m,n,e non nul"

    # Décomposition binaire de e
    base2_e = bin(e)[2:] if e >= 0 else bin(e)[3:]
    base2_e = base2_e

    # Calcul des m à la puissance, la suite des puissances de 2, le tout modulo n
    puissance_modulo = [m % n]
    for i in range(1, len(base2_e)):
        puissance_modulo.append((puissance_modulo[i - 1] * puissance_modulo[i - 1]) % n)
    puissance_modulo.reverse()

    total = 1
    # Calcul de m puissance e, modulo n
    for i in range(len(base2_e) - 1, -1, -1):
        if base2_e[i] == "1":
            total *= puissance_modulo[i]
            total %= n
    return total