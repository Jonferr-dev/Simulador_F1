import json
import os
from datetime import datetime
from simulador import simular_voltas, calcular_estatisticas, classificar_consistencia, formatar_tempo, PNEUS, Max_voltas

sessoes = []

ARQUIVO = "dados/sessoes.json"

def ler_inteiro(mensagem, minimo, maximo):
    while True:
        try:
            valor = int(input(mensagem))
            if minimo <= valor <= maximo:
                return valor
            else:
                print(f"Por favor, digite um número entre {minimo} e {maximo}.")
        except ValueError:
            print("Entrada inválida. Por favor, digite um número inteiro.")

def escolher_opcao(mensagem, opcoes):
    print(mensagem)
    for i in range(len(opcoes)):
        print(f"[{i + 1}] {opcoes[i]}")
    escolha = ler_inteiro("Opção: ", 1, len(opcoes))
    return opcoes[escolha - 1]

def atualizar_id():
    for i in range(len(sessoes)):
        sessoes[i]["id"] = i + 1

def ler_estrategia():
    num_voltas = ler_inteiro(f"Número de voltas (1 a {Max_voltas}): ", 1, Max_voltas)
    pneu_inicial = escolher_opcao("Pneu de largada:", list(PNEUS.keys()))

    max_pits = min(2, num_voltas - 1)
    num_pits = ler_inteiro(f"Quantos pit stops? (0 a {max_pits}): ", 0, max_pits)

    pit_stops = []
    volta_anterior = 1
    for i in range(num_pits):
        print(f"\n> Pit Stop {i + 1}")
        volta = ler_inteiro(f"Em que volta? ({volta_anterior + 1} a {num_voltas}): ", volta_anterior + 1, num_voltas)
        pneu = escolher_opcao("Pneu colocado:", list(PNEUS.keys()))
        pit_stops.append({"volta": volta, "pneu": pneu})
        volta_anterior = volta

    return num_voltas, pneu_inicial, pit_stops

def criar_sessao():
    print("\n--- NOVA SESSÃO - INTERLAGOS ---")

    tipo = escolher_opcao("Tipo de sessão:", ["Treino", "Classificação", "Corrida"])

    num_voltas, pneu_inicial, pit_stops = ler_estrategia()

    posicao_inicial = ler_inteiro("Posição inicial(1 a 22): ", 1, 22)
    posicao_final = ler_inteiro("Posição final(1 a 22): ", 1, 22)

    voltas = simular_voltas(num_voltas, pneu_inicial, pit_stops)
    estatisticas = calcular_estatisticas(voltas)

    sessao = {
        "id": 0,
        "data": datetime.now().strftime("%d/%m/%Y %H:%M:%S"),
        "tipo": tipo,
        "circuito": "Interlagos",
        "condicoes": "Seco",
        "num_voltas": num_voltas,
        "pneu_inicial": pneu_inicial,
        "pit_stops": pit_stops,
        "posicao_inicial": posicao_inicial,
        "posicao_final": posicao_final,
        "voltas": voltas,
        "estatisticas": estatisticas
    }
    sessoes.append(sessao)
    atualizar_id()
    print(f"\nSessão {sessao['id']} registrada!")
    print(f" melhor volta: {formatar_tempo(estatisticas['melhor'])}( volta {estatisticas['volta_mais_rapida']})")
    print(f" consistência: {classificar_consistencia(estatisticas['consistencia'])}")

def consultar_sessoes_id(id_procurado):
    for s in sessoes:
        if s["id"] == id_procurado:
            return s
    return None

def listar_sessoes():

    print("\n--- SESSÕES REGISTRADAS ---")
    for s in sessoes:
        estatisticas = s["estatisticas"]
        print(f"[{s['id']}] {s['data']} | {s['tipo']} | {s['num_voltas']} voltas | "
              f"P{s['posicao_inicial']} -> P{s['posicao_final']} | melhor {formatar_tempo(estatisticas['melhor'])}")

def consultar_sessoes():
    if len(sessoes) == 0:
        print("\nNenhuma sessão registrada.")
        return

    listar_sessoes()

    id_escolhido = ler_inteiro("\nDigite o ID da sessão para detalhes (0 para voltar): ", 0, 9999)
    if id_escolhido == 0:
        return

    sessao = consultar_sessoes_id(id_escolhido)
    if sessao is None:
        print("Sessão não encontrada.")
        return

    print(f"\n--- DETALHES DA SESSÃO {sessao['id']} - {sessao['tipo']} ---")
    for v in sessao["voltas"]:
        pit = " (BOX)" if v["pit"] else ""
        print(f"Volta {v['volta']:>2}: {formatar_tempo(v['tempo'])} | {v['pneu']} |  {v['desgaste']}%{pit}")

    estatisticas = sessao["estatisticas"]
    print(f"\nMelhor: {formatar_tempo(estatisticas['melhor'])} (volta {estatisticas['volta_mais_rapida']}) | "
          f"Pior: {formatar_tempo(estatisticas['pior'])} | Média: {formatar_tempo(estatisticas['media'])}")
    print(f"Total: {formatar_tempo(estatisticas['total'])} | Pits: {estatisticas['num_pits']} | "
          f"Consistência: {estatisticas['consistencia']} s ({classificar_consistencia(estatisticas['consistencia'])})")

def alterar_sessao():

    if len(sessoes) == 0:
        print("\nNenhuma sessão registrada.")
        return

    listar_sessoes()
    id_escolhido = ler_inteiro("\nDigite o ID da sessão para alterar (0 para voltar): ", 0, 9999)
    if id_escolhido == 0:
        return

    sessao = consultar_sessoes_id(id_escolhido)
    if sessao is None:
        print("Sessão não encontrada.")
        return

    campo = escolher_opcao("\n O que deseja alterar?", ["Tipo de sessão", "Posição inicial", "Posição final", "Voltas, pneus e pit stops (nova simulação)"])
    if campo == "Tipo de sessão":
        sessao["tipo"] = escolher_opcao("Novo tipo:", ["Treino", "Classificação", "Corrida"])

    elif campo == "Posição inicial":
        sessao["posicao_inicial"] = ler_inteiro("Nova posição inicial (1 a 22): ", 1, 22)
    elif campo == "Posição final":
        sessao["posicao_final"] = ler_inteiro("Nova posição final (1 a 22): ", 1, 22)

    else:
        num_voltas, pneu_inicial, pit_stops = ler_estrategia()
        sessao["num_voltas"] = num_voltas
        sessao["pneu_inicial"] = pneu_inicial
        sessao["pit_stops"] = pit_stops
        sessao["voltas"] = simular_voltas(num_voltas, pneu_inicial, pit_stops)
        sessao["estatisticas"] = calcular_estatisticas(sessao["voltas"])

    print(f"\nSessão {sessao['id']} alterada!")

def excluir_sessao():
    if len(sessoes) == 0:
        print("\nNenhuma sessão registrada.")
        return

    listar_sessoes()
    id_escolhido = ler_inteiro("\nDigite o ID da sessão para excluir (0 para voltar): ", 0, 9999)
    if id_escolhido == 0:
        return

    sessao = consultar_sessoes_id(id_escolhido)
    if sessao is None:
        print("Sessão não encontrada.")
        return

    confirmacao = input(f"Tem certeza que deseja excluir a sessão {sessao['id']}? (s/n): ").strip().lower()
    if confirmacao == 's':
        sessoes.remove(sessao)
        atualizar_id()
        print(f"\nSessão {sessao['id']} excluída!")
    else:
        print("Exclusão cancelada.")

def carregar_sessoes():
    if not os.path.exists(ARQUIVO):
        return
    with open(ARQUIVO, "r", encoding="utf-8") as arquivo:
        sessoes.extend(json.load(arquivo))
    atualizar_id()
    print(f"{len(sessoes)} sessão(ões) carregada(s)")

def salvar_sessoes():
    os.makedirs("dados", exist_ok=True)
    with open(ARQUIVO, "w", encoding="utf-8") as arquivo:
        json.dump(sessoes, arquivo, ensure_ascii=False, indent=4)
    print(f"{len(sessoes)} sessão(ões) salva(s) em {ARQUIVO}")