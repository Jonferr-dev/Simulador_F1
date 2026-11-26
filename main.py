from crud import criar_sessao, consultar_sessoes, alterar_sessao, excluir_sessao, salvar_sessoes, carregar_sessoes

carregar_sessoes()

def menu():
    print("=" * 60)
    print("MONITOR DE DESEMPENHO EM CORRIDAS - FÓRMULA 1")
    print("=" * 60)
    print("[1] Criar nova sessão")
    print("[2] Consultar sessões")
    print("[3] Alterar sessão")
    print("[4] Excluir sessão")
    print("[0] Salvar e sair")

while True:
    menu()
    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        criar_sessao()
    elif opcao == "2":
        consultar_sessoes()
    elif opcao == "3":
        alterar_sessao()
    elif opcao == "4":
        excluir_sessao()
    elif opcao == "0":
        salvar_sessoes()
        print("\nSaindo do programa...")
        break
    else:
        print("\nOpção inválida. Tente novamente.")
