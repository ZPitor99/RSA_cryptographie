import math

"""
    _summary_
    Mise en application de l'encodage et décodage Vername
"""

def codage_vername(mot: str, clef: str):
    """
    La fonction applique le l'encodage, décodage Vername.
    xor = ^
    
    Args:
        mot(str): Le mot à encoder ou décider, une chaine de 0 ou 1
        clef(str): La clef de codage, une suite de 0 ou 1

    Returns:
        str: Le mot codé ou décodé
    """
    resultat = ''
    for i in range(0, len(mot)):
        # Prise du bit dans la clef correspondant à la position dans le mot
        b_clef_courant = clef[i % len(clef)]

        # Application du xor
        resultat += str(int(mot[i]) ^ int(b_clef_courant))

    return resultat


code = codage_vername('10001110110', '0011')
decode = codage_vername(code, '0011')

print("Vername :\n", code, decode)