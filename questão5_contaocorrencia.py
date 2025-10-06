# questão5_contaocorrencia.py
def ContaOcorrencia(vet, elemento) -> int:
    """
    Conta recursivamente quantas vezes 'elemento' aparece em 'vet'.
    """
    if not vet:
        return 0
    cont = 1 if vet[0] == elemento else 0
    return cont + ContaOcorrencia(vet[1:], elemento)


# Exemplos de uso solicitadas pelo professor:
print("=== Questão 5 – ContaOcorrencia ===")
vetor = [2, 3, 2, 4, 2, 5, 2]
print("Vetor:", vetor)
print("Elemento procurado: 2")
print("Ocorrências =", ContaOcorrencia(vetor, 2))
