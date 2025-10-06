# questão4_palindromo.py
def Palindromo(palavra: str) -> bool:
    """
    Verifica recursivamente se uma palavra é palíndromo.
    Ignora maiúsculas e espaços.
    """
    palavra = "".join(ch.lower() for ch in palavra if ch.isalnum())
    if len(palavra) <= 1:
        return True
    if palavra[0] != palavra[-1]:
        return False
    return Palindromo(palavra[1:-1])


# Exemplos de uso solicitadas pelo professor:
print("=== Questão 4 – Palindromo ===")
testes = ["arara", "A mala nada na lama", "Python", "Socorram-me, subi no ônibus em Marrocos"]
for t in testes:
    print(f"'{t}' -> {Palindromo(t)}")
