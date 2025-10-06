# questão3_somalista.py
def SomaLista(lista) -> float:
    """
    Soma recursivamente todos os elementos de uma lista numérica.
    Lista vazia → 0
    """
    if not lista:
        return 0
    return lista[0] + SomaLista(lista[1:])


# Exemplos de uso solicitadas pelo professor:
print("=== Questão 3 – SomaLista ===")
exemplo = [1, 3, 5, 7, 9]
print("Lista:", exemplo)
print("SomaLista(lista) =", SomaLista(exemplo))
