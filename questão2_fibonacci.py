# questão2_fibonacci.py
def F(n: int) -> int:
    """
    Retorna o n-ésimo número da sequência de Fibonacci recursivamente.
    F(0)=0, F(1)=1
    """
    if n < 0:
        raise ValueError("n deve ser >= 0")
    if n == 0:
        return 0
    if n == 1:
        return 1
    return F(n - 1) + F(n - 2)


# Exemplos de uso solicitadas pelo professor:
print("=== Questão 2 – Fibonacci ===")
for i in range(0, 10):
    print(f"F({i}) = {F(i)}")
