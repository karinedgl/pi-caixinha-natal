import csv
from datetime import datetime
from pathlib import Path

from busca_ordenacao import (
    busca_sequencial,
    busca_binaria,
    ordenar_insercao
)

ARQUIVO = Path(__file__).with_name("contribuicoes.csv")
CAMPOS = ["unidade", "valor_pix", "data_pix"]

contribuicoes = []


def carregar():
    """Carrega as contribuições salvas no arquivo CSV."""
    contribuicoes.clear()

    if not ARQUIVO.exists():
        return

    with open(ARQUIVO, "r", newline="", encoding="utf-8") as arquivo:
        leitor = csv.DictReader(arquivo)
        for linha in leitor:
            try:
                contribuicoes.append({
                    "unidade": linha["unidade"].strip(),
                    "valor_pix": float(linha["valor_pix"]),
                    "data_pix": linha["data_pix"].strip()
                })
            except (KeyError, ValueError):
                print("Aviso: um registro inválido foi ignorado.")


def salvar():
    """Grava todos os registros no arquivo CSV."""
    with open(ARQUIVO, "w", newline="", encoding="utf-8") as arquivo:
        escritor = csv.DictWriter(arquivo, fieldnames=CAMPOS)
        escritor.writeheader()
        escritor.writerows(contribuicoes)


def ler_valor(mensagem):
    while True:
        try:
            valor = float(input(mensagem).replace(",", "."))
            if valor > 0:
                return round(valor, 2)
            print("O valor deve ser maior que zero.")
        except ValueError:
            print("Digite um valor válido. Exemplo: 50,00")


def ler_data(mensagem):
    while True:
        data = input(mensagem).strip()
        try:
            datetime.strptime(data, "%d/%m/%Y")
            return data
        except ValueError:
            print("Data inválida. Utilize o formato DD/MM/AAAA.")


def mostrar(registro):
    print(
        f"Unidade: {registro['unidade']:<10} | "
        f"Valor: R$ {registro['valor_pix']:>8.2f} | "
        f"Data Pix: {registro['data_pix']}"
    )


def cadastrar():
    print("\n--- CADASTRAR CONTRIBUIÇÃO ---")
    unidade = input("Unidade residencial (ex.: 501 A): ").strip().upper()

    if not unidade:
        print("A unidade residencial é obrigatória.")
        return

    posicao, _ = busca_sequencial(contribuicoes, unidade, "unidade")
    if posicao != -1:
        print("Já existe uma contribuição cadastrada para essa unidade.")
        print("Se a unidade precisar registrar mais de uma contribuição,")
        print("adapte o cadastro para permitir lançamentos múltiplos.")
        return

    valor = ler_valor("Valor Pix (R$): ")
    data = ler_data("Data Pix (DD/MM/AAAA): ")

    contribuicoes.append({
        "unidade": unidade,
        "valor_pix": valor,
        "data_pix": data
    })
    salvar()
    print("Contribuição cadastrada com sucesso!")


def listar(lista=None):
    registros = contribuicoes if lista is None else lista

    print("\n--- CONTRIBUIÇÕES REGISTRADAS ---")
    if not registros:
        print("Nenhuma contribuição cadastrada.")
        return

    for registro in registros:
        mostrar(registro)


def consultar():
    print("\n--- CONSULTAR POR UNIDADE ---")
    unidade = input("Digite a unidade residencial: ").strip().upper()

    ordenadas = ordenar_insercao(contribuicoes, "unidade")
    posicao, comparacoes = busca_binaria(ordenadas, unidade, "unidade")

    if posicao == -1:
        print(f"Unidade {unidade} não encontrada.")
    else:
        mostrar(ordenadas[posicao])

    print(f"Comparações realizadas na busca binária: {comparacoes}")


def ordenar_valor():
    ordenadas = ordenar_insercao(contribuicoes, "valor_pix")
    print("\n--- CONTRIBUIÇÕES ORDENADAS POR VALOR (CRESCENTE) ---")
    listar(ordenadas)


def ordenar_data():
    # A conversão para AAAA-MM-DD permite ordenar cronologicamente.
    ordenadas = sorted(
        contribuicoes,
        key=lambda item: datetime.strptime(item["data_pix"], "%d/%m/%Y")
    )
    print("\n--- CONTRIBUIÇÕES ORDENADAS POR DATA ---")
    listar(ordenadas)


def relatorio():
    print("\n--- RELATÓRIO FINANCEIRO ---")
    if not contribuicoes:
        print("Não existem contribuições para gerar o relatório.")
        return

    valores = [item["valor_pix"] for item in contribuicoes]
    total = sum(valores)
    maior = max(contribuicoes, key=lambda item: item["valor_pix"])
    menor = min(contribuicoes, key=lambda item: item["valor_pix"])

    print(f"Quantidade de contribuições: {len(contribuicoes)}")
    print(f"Total arrecadado: R$ {total:.2f}")
    print(f"Valor médio: R$ {total / len(contribuicoes):.2f}")
    print(
        f"Maior contribuição: R$ {maior['valor_pix']:.2f} "
        f"(Unidade {maior['unidade']})"
    )
    print(
        f"Menor contribuição: R$ {menor['valor_pix']:.2f} "
        f"(Unidade {menor['unidade']})"
    )


def menu():
    carregar()

    while True:
        print("\n==========================================")
        print(" CONTROLE DA CAIXINHA DE NATAL - CONDOMÍNIO")
        print("==========================================")
        print("1 - Cadastrar contribuição")
        print("2 - Listar contribuições")
        print("3 - Consultar por unidade residencial")
        print("4 - Ordenar por valor Pix")
        print("5 - Ordenar por data Pix")
        print("6 - Gerar relatório financeiro")
        print("7 - Salvar registros")
        print("0 - Sair")

        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            cadastrar()
        elif opcao == "2":
            listar()
        elif opcao == "3":
            consultar()
        elif opcao == "4":
            ordenar_valor()
        elif opcao == "5":
            ordenar_data()
        elif opcao == "6":
            relatorio()
        elif opcao == "7":
            salvar()
            print("Registros salvos com sucesso!")
        elif opcao == "0":
            salvar()
            print("Dados salvos. Sistema encerrado.")
            break
        else:
            print("Opção inválida. Tente novamente.")


if __name__ == "__main__":
    menu()
