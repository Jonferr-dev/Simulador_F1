# 🏎️ Simulador F1 - Interlagos

Sistema em Python para registrar o desempenho em sessões de Fórmula 1 no circuito de Interlagos, com as operações de incluir, consultar, alterar e excluir (CRUD).

> 📚 **Projeto de estudo** desenvolvido no início da faculdade para praticar listas, funções, repetição e arquivos. Ainda está em desenvolvimento e deve ganhar novas funcionalidades.

## ▶️ Como rodar

```
py main.py
```

## ⚙️ Funcionalidades

- **Criar sessão:** o usuário informa o tipo (Treino, Classificação ou Corrida), o número de voltas (até 71), o pneu de largada, até 2 pit stops e as posições inicial e final. O sistema simula as voltas sozinho
- **Consultar:** lista as sessões e mostra o tempo de cada volta, o pneu, o desgaste, os pits, a melhor e a pior volta, a média, o tempo total e a consistência
- **Alterar:** muda o tipo, as posições ou a estratégia de pneus (nesse caso, a sessão é simulada de novo)
- **Excluir:** remove a sessão após confirmação e reorganiza os IDs em sequência
- **Salvar e sair:** grava tudo em `dados/sessoes.json`, que é carregado ao abrir o programa

## 🎲 Simulação das voltas

Os tempos são gerados aleatoriamente a partir de **1:10.500** (média em Interlagos), com variação de ± 0,4 s e limite entre 1:08 e 1:20. Cada pneu tem um ritmo e um desgaste diferentes, e o desgaste deixa as voltas mais lentas. No pit stop, o pneu é trocado, o desgaste zera e são somados 21 s ao tempo total.

| Pneu  | Ritmo         | Desgaste por volta |
|-------|---------------|--------------------|
| Macio | −0,6 s        | 2,0 %              |
| Médio | tempo base    | 1,5 %              |
| Duro  | +0,5 s        | 1,1 %              |

A **consistência** é calculada pelo desvio padrão dos tempos: quanto menor, mais regular foi o ritmo.

## 📁 Estrutura

```
main.py        → menu principal
crud.py        → funções do CRUD e do arquivo
simulador.py   → simulação das voltas e estatísticas
dados/         → arquivo sessoes.json
```

## 🚧 Próximos passos

Outros circuitos, condições de chuva, filtros de pesquisa, comparação entre sessões e gráficos.
