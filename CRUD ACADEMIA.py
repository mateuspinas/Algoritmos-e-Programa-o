# CRUD de exercícios de academia - versão final (funções, listas, append e remove)

exercicios = []


# ---------- validação de entrada ----------
def e_inteiro(texto):
    if texto == "":
        return False
    for letra in texto:
        if letra not in "0123456789":
            return False
    return True


def e_decimal(texto):
    digitos = 0
    for letra in texto:
        if letra in "0123456789":
            digitos = digitos + 1
        elif letra != ".":
            return False
    return digitos > 0 and texto.count(".") <= 1


def ler_inteiro(mensagem, atual=None):
    while True:
        texto = input(mensagem)
        if texto == "" and atual is not None:  # na atualização, vazio mantém o valor
            return atual
        if e_inteiro(texto):
            return int(texto)
        print("Valor inválido: digite um número inteiro.")


def ler_decimal(mensagem, atual=None):
    while True:
        texto = input(mensagem).replace(",", ".")
        if texto == "" and atual is not None:
            return atual
        if e_decimal(texto):
            return float(texto)
        print("Valor inválido: digite um número (ex.: 12.5).")


# ---------- apoio ----------
def descrever(e):
    return (e["nome"] + " | Grupo: " + e["grupo"] + " | " + str(e["series"]) + "x"
            + str(e["repeticoes"]) + " | Carga: " + str(e["carga"]) + " kg")


def somar_volume(lista, i=0):
    # recursiva: caso base = fim da lista; passo = volume do item i + volume dos próximos
    if i == len(lista):
        return 0.0
    item = lista[i]
    return item["series"] * item["repeticoes"] * item["carga"] + somar_volume(lista, i + 1)


def escolher_posicao():
    if len(exercicios) == 0:
        print("Nenhum exercício cadastrado.")
        return -1
    listar()
    texto = input("Número do exercício: ")
    if e_inteiro(texto) and int(texto) >= 1 and int(texto) <= len(exercicios):
        return int(texto) - 1
    print("Número inválido.")
    return -1


# ---------- CRUD ----------
def cadastrar():
    nome = input("Nome do exercício: ")
    if nome == "":
        print("O nome não pode ficar vazio.")
        return
    grupo = input("Grupo muscular: ")
    series = ler_inteiro("Número de séries: ")
    repeticoes = ler_inteiro("Repetições por série: ")
    carga = ler_decimal("Carga (kg): ")
    exercicios.append({"nome": nome, "grupo": grupo, "series": series,
                       "repeticoes": repeticoes, "carga": carga})
    print("Exercício cadastrado com sucesso!")


def listar():
    if len(exercicios) == 0:
        print("Nenhum exercício cadastrado.")
        return
    print("\n--- Lista de exercícios ---")
    for i in range(len(exercicios)):
        print(str(i + 1) + ") " + descrever(exercicios[i]))
    print("Volume total do treino: " + str(somar_volume(exercicios)) + " kg")


def buscar():
    termo = input("Nome (ou parte do nome) a buscar: ").lower()
    if termo == "":
        print("Digite ao menos uma letra.")
        return
    achou = False
    for e in exercicios:
        if termo in e["nome"].lower():
            print(descrever(e))
            achou = True
    if not achou:
        print("Nenhum exercício encontrado.")


def atualizar():
    pos = escolher_posicao()
    if pos == -1:
        return
    e = exercicios[pos]
    print("(Deixe em branco para manter o valor atual)")
    novo = input("Nome [" + e["nome"] + "]: ")
    if novo != "":
        e["nome"] = novo
    novo = input("Grupo [" + e["grupo"] + "]: ")
    if novo != "":
        e["grupo"] = novo
    e["series"] = ler_inteiro("Séries [" + str(e["series"]) + "]: ", e["series"])
    e["repeticoes"] = ler_inteiro("Repetições [" + str(e["repeticoes"]) + "]: ", e["repeticoes"])
    e["carga"] = ler_decimal("Carga [" + str(e["carga"]) + "]: ", e["carga"])
    print("Exercício atualizado!")


def remover():
    pos = escolher_posicao()
    if pos == -1:
        return
    item = exercicios[pos]
    confirma = input("Remover '" + item["nome"] + "'? (s/n): ").lower()
    if confirma == "s":
        exercicios.remove(item)
        print("Exercício removido!")
    else:
        print("Remoção cancelada.")


# ---------- menu ----------
def menu():
    print("\n===== ACADEMIA - EXERCÍCIOS =====")
    print("1 - Cadastrar\n2 - Listar\n3 - Buscar por nome\n4 - Atualizar\n5 - Remover\n0 - Sair")
    return input("Escolha uma opção: ")


def main():
    rodando = True
    while rodando:
        opcao = menu()
        if opcao == "1":
            cadastrar()
        elif opcao == "2":
            listar()
        elif opcao == "3":
            buscar()
        elif opcao == "4":
            atualizar()
        elif opcao == "5":
            remover()
        elif opcao == "0":
            print("Até o próximo treino!")
            rodando = False
        else:
            print("Opção inválida.")


main()
