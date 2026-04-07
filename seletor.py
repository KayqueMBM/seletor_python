# Sistema simples de seleção de doenças crônicas

def mostrar_opcoes(doencas):
    print("\nSelecione suas condições crônicas:")
    for i, d in enumerate(doencas, start=1):
        print(f"{i}. {d}")
    print(f"{len(doencas) + 1}. Outras")

def selecionar_doencas(doencas):
    selecionadas = []

    mostrar_opcoes(doencas)

    entrada = input("\nDigite os números separados por vírgula (ex: 1,3): ")

    try:
        escolhas = [int(x.strip()) for x in entrada.split(",")]

        for escolha in escolhas:
            if 1 <= escolha <= len(doencas):
                selecionadas.append(doencas[escolha - 1])

            elif escolha == len(doencas) + 1:
                outra = input("Digite o nome da outra condição: ")
                selecionadas.append(outra)

            else:
                print(f"Opção inválida ignorada: {escolha}")

    except ValueError:
        print("Entrada inválida. Use números separados por vírgula.")

    return selecionadas

def main():
    doencas_comuns = [
        "Diabetes",
        "Hipertensão",
        "Asma",
        "Doença cardíaca",
        "Doença renal crônica"
    ]

    selecionadas = selecionar_doencas(doencas_comuns)

    print("\nResumo das condições selecionadas:")
    if selecionadas:
        for d in selecionadas:
            print(f"- {d}")
    else:
        print("Nenhuma condição informada.")

if __name__ == "__main__":
    main()