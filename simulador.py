import random
import statistics

Tempo_minimo = 68.0
Tempo_base = 70.5
Tempo_maximo = 80.0
Variacao = 0.4
Penalidade_Desgaste = 0.03
Max_voltas = 71
Perda_pit = 21.0


PNEUS = {
    "Duro": {"ritmo": 0.5, "desgaste": 1.1},
    "Médio": {"ritmo": 0.0, "desgaste": 1.5},
    "Macio": {"ritmo": -0.6, "desgaste": 2.0},
}

def tempo_volta(pneu, desgaste):
    tempo = Tempo_base + PNEUS[pneu]["ritmo"]
    tempo = tempo + desgaste * Penalidade_Desgaste
    tempo = tempo + random.uniform(-Variacao, Variacao)

    tempo = max(Tempo_minimo, min(tempo, Tempo_maximo))
    return round(tempo, 3)

def formatar_tempo(segundos):
    minutos = int(segundos // 60)
    segundos_restantes = segundos % 60
    return f"{minutos}:{segundos_restantes:06.3f}"

def simular_voltas(num_voltas, pneu_inicial, pit_stops):
    voltas = []
    pneu_atual = pneu_inicial
    desgaste = 0.0

    for numero in range(1, num_voltas + 1):
        teve_pit = False

        for pit in pit_stops:
            if pit["volta"] == numero:
                pneu_atual = pit["pneu"]
                desgaste = 0.0
                teve_pit = True

        desgaste = desgaste + PNEUS[pneu_atual]["desgaste"]
        desgaste = min(desgaste, 100.0)

        tempo = tempo_volta(pneu_atual, desgaste)

        voltas.append({
            "volta": numero,
            "tempo": tempo,
            "pneu": pneu_atual,
            "desgaste": round(desgaste, 1),
            "pit": teve_pit,
        })
    return voltas

def calcular_estatisticas(voltas):
    tempos = []
    num_pits = 0

    for v in voltas:
        tempos.append(v["tempo"])
        if v["pit"]:
            num_pits += 1
    melhor = min(tempos)
    pior = max(tempos)
    media = sum(tempos) / len(tempos)
    total = sum(tempos) + num_pits * Perda_pit
    consistencia = statistics.pstdev(tempos)
    volta_mais_rapida = tempos.index(melhor) + 1

    return {
        "melhor": round(melhor, 3),
        "pior": round(pior, 3),
        "media": round(media, 3),
        "total": round(total, 3),
        "consistencia": round(consistencia, 3),
        "volta_mais_rapida": volta_mais_rapida,
        "num_pits": num_pits
    }

def classificar_consistencia(desvio):
    if desvio < 0.5:
        return "Excelente"
    elif desvio < 1.0:
        return "Boa"
    elif desvio < 1.5:
        return "Regular"
    else:
        return "Ruim"

