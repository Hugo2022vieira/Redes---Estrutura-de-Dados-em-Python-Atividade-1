# questão1_fatorial.py
def Fatorial(n: int) -> int:
    """
    Calcula o fatorial de n recursivamente.
    Casos-base: 0! = 1, 1! = 1
    """
    if n < 0:
        raise ValueError("n deve ser >= 0")
    if n == 0 or n == 1:
        return 1
    return n * Fatorial(n - 1)


# Exemplos de uso solicitadas pelo professor:
print("=== Questão 1 – Fatorial ===")
for i in [0, 1, 5, 10]:
    print(f"Fatorial({i}) = {Fatorial(i)}")
