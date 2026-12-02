def busca_sequencial(registros, valor, chave):
    """Procura um valor percorrendo os registros um a um."""
    comparacoes = 0

    for i in range(len(registros)):
        comparacoes += 1
        if registros[i][chave] == valor:
            return i, comparacoes

    return -1, comparacoes


def busca_binaria(registros, valor, chave):
    """
    Procura um valor em uma lista previamente ordenada pela chave.
    Retorna a posição encontrada e a quantidade de comparações.
    """
    inicio = 0
    fim = len(registros) - 1
    comparacoes = 0

    while inicio <= fim:
        meio = (inicio + fim) // 2
        comparacoes += 1

        if registros[meio][chave] == valor:
            return meio, comparacoes
        elif registros[meio][chave] < valor:
            inicio = meio + 1
        else:
            fim = meio - 1

    return -1, comparacoes


def ordenar_insercao(registros, chave):
    """Ordena os registros em ordem crescente pelo método de inserção."""
    lista = registros[:]

    for i in range(1, len(lista)):
        atual = lista[i]
        j = i - 1

        while j >= 0 and lista[j][chave] > atual[chave]:
            lista[j + 1] = lista[j]
            j -= 1

        lista[j + 1] = atual

    return lista
