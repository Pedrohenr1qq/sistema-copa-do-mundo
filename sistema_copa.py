"""
Sistema Simplificado de Gerenciamento da Copa do Mundo - Fase de Grupos
Estrutura de Dados - UFMA - Trabalho Final
"""

import json
import os
import random

ARQUIVO_DADOS = "dados_copa.json"

# Estilização ANSI para console
C_RESET = "\033[0m"
C_VERDE = "\033[92m"
C_AMARELO = "\033[93m"
C_VERMELHO = "\033[91m"
C_CIANO = "\033[96m"

# Estrutura inicial de dados atendendo o mínimo do edital
DADOS_INICIAIS = {
    "grupos": {
        "A": ["Catar", "Equador", "Senegal", "Holanda"],
        "B": ["Inglaterra", "Ira", "EUA", "Pais de Gales"]
    },
    "selecoes": {
        "Catar": {"grupo": "A", "pontos": 0, "vitorias": 0, "empates": 0, "derrotas": 1, "gols_marcados": 0, "gols_sofridos": 2, "saldo_gols": -2, "jogos_jogados": 1},
        "Equador": {"grupo": "A", "pontos": 3, "vitorias": 1, "empates": 0, "derrotas": 0, "gols_marcados": 2, "gols_sofridos": 0, "saldo_gols": 2, "jogos_jogados": 1},
        "Senegal": {"grupo": "A", "pontos": 0, "vitorias": 0, "empates": 0, "derrotas": 1, "gols_marcados": 0, "gols_sofridos": 2, "saldo_gols": -2, "jogos_jogados": 1},
        "Holanda": {"grupo": "A", "pontos": 3, "vitorias": 1, "empates": 0, "derrotas": 0, "gols_marcados": 2, "gols_sofridos": 0, "saldo_gols": 2, "jogos_jogados": 1},
        "Inglaterra": {"grupo": "B", "pontos": 3, "vitorias": 1, "empates": 0, "derrotas": 0, "gols_marcados": 6, "gols_sofridos": 2, "saldo_gols": 4, "jogos_jogados": 1},
        "Ira": {"grupo": "B", "pontos": 0, "vitorias": 0, "empates": 0, "derrotas": 1, "gols_marcados": 2, "gols_sofridos": 6, "saldo_gols": -4, "jogos_jogados": 1},
        "EUA": {"grupo": "B", "pontos": 1, "vitorias": 0, "empates": 1, "derrotas": 0, "gols_marcados": 1, "gols_sofridos": 1, "saldo_gols": 0, "jogos_jogados": 1},
        "Pais de Gales": {"grupo": "B", "pontos": 1, "vitorias": 0, "empates": 1, "derrotas": 0, "gols_marcados": 1, "gols_sofridos": 1, "saldo_gols": 0, "jogos_jogados": 1}
    },
    "jogadores": {
        "Enner Valencia|Equador": {"posicao": "Atacante", "gols": 3},
        "Cody Gakpo|Holanda": {"posicao": "Atacante", "gols": 3},
        "Harry Kane|Inglaterra": {"posicao": "Atacante", "gols": 2},
        "Bukayo Saka|Inglaterra": {"posicao": "Meio-campo", "gols": 3},
        "Marcus Rashford|Inglaterra": {"posicao": "Atacante", "gols": 3},
        "Mehdi Taremi|Ira": {"posicao": "Atacante", "gols": 2},
        "Christian Pulisic|EUA": {"posicao": "Meio-campo", "gols": 1},
        "Timothy Weah|EUA": {"posicao": "Atacante", "gols": 1},
        "Gareth Bale|Pais de Gales": {"posicao": "Atacante", "gols": 1},
        "Boulaye Dia|Senegal": {"posicao": "Atacante", "gols": 1}
    },
    "partidas": {
        "Equador|Catar": {"gols_mandante": 2, "gols_visitante": 0},
        "Inglaterra|Ira": {"gols_mandante": 6, "gols_visitante": 2},
        "EUA|Pais de Gales": {"gols_mandante": 1, "gols_visitante": 1},
        "Senegal|Holanda": {"gols_mandante": 0, "gols_visitante": 2}
    }
}


def carregar_dados():
    if os.path.exists(ARQUIVO_DADOS):
        try:
            with open(ARQUIVO_DADOS, "r", encoding="utf-8") as f:
                return json.load(f)
        except:
            print(f"{C_VERMELHO}Erro ao carregar dados. Usando dados padrão.{C_RESET}")
    return DADOS_INICIAIS


def salvar_dados(dados):
    try:
        with open(ARQUIVO_DADOS, "w", encoding="utf-8") as f:
            json.dump(dados, f, indent=4, ensure_ascii=False)
    except Exception as e:
        print(f"{C_VERMELHO}Erro ao salvar os dados: {e}{C_RESET}")


def ler_inteiro(mensagem, minimo=0):
    while True:
        try:
            valor = int(input(mensagem))
            if valor < minimo:
                print(f"{C_VERMELHO}O número deve ser no mínimo {minimo}.{C_RESET}")
                continue
            return valor
        except ValueError:
            print(f"{C_VERMELHO}Entrada inválida. Digite um número inteiro.{C_RESET}")


def ler_texto_nao_vazio(mensagem):
    while True:
        entrada = input(mensagem).strip()
        if not entrada:
            print(f"{C_VERMELHO}Este campo não pode ficar vazio.{C_RESET}")
            continue
        return entrada


def atualizar_tabela(selecoes, mandante, visitante, gm, gv):
    # Atualiza gols e jogos
    for sel, gols_pro, gols_contra in [(mandante, gm, gv), (visitante, gv, gm)]:
        selecoes[sel]["gols_marcados"] += gols_pro
        selecoes[sel]["gols_sofridos"] += gols_contra
        selecoes[sel]["saldo_gols"] = selecoes[sel]["gols_marcados"] - selecoes[sel]["gols_sofridos"]
        selecoes[sel]["jogos_jogados"] += 1

    # Atualiza pontos, vitórias, empates e derrotas
    if gm > gv:
        selecoes[mandante]["pontos"] += 3
        selecoes[mandante]["vitorias"] += 1
        selecoes[visitante]["derrotas"] += 1
    elif gv > gm:
        selecoes[visitante]["pontos"] += 3
        selecoes[visitante]["vitorias"] += 1
        selecoes[mandante]["derrotas"] += 1
    else:
        selecoes[mandante]["pontos"] += 1
        selecoes[mandante]["empates"] += 1
        selecoes[visitante]["pontos"] += 1
        selecoes[visitante]["empates"] += 1


def registrar_partida(dados):
    print(f"\n{C_CIANO}=== REGISTRAR RESULTADO DE JOGO ==={C_RESET}")
    mandante = ler_texto_nao_vazio("Mandante: ")
    visitante = ler_texto_nao_vazio("Visitante: ")

    if mandante not in dados["selecoes"] or visitante not in dados["selecoes"]:
        print(f"{C_VERMELHO}Uma ou ambas as seleções não estão cadastradas.{C_RESET}")
        return

    if mandante == visitante:
        print(f"{C_VERMELHO}Confronto inválido (mesma seleção).{C_RESET}")
        return

    gm = ler_inteiro(f"Gols de {mandante}: ")
    gv = ler_inteiro(f"Gols de {visitante}: ")

    chave = f"{mandante}|{visitante}"
    dados["partidas"][chave] = {"gols_mandante": gm, "gols_visitante": gv}
    atualizar_tabela(dados["selecoes"], mandante, visitante, gm, gv)
    print(f"{C_VERDE}Jogo registrado com sucesso!{C_RESET}")

    # Registro rápido de gols dos jogadores
    if gm + gv > 0:
        op = input("Deseja atribuir os gols aos jogadores? (S/N): ").strip().upper()
        if op == "S":
            for sel, gols in [(mandante, gm), (visitante, gv)]:
                print(f"\nDistribuindo {gols} gol(s) para a seleção de {sel}:")
                for _ in range(gols):
                    nome = ler_texto_nao_vazio("Nome do jogador: ")
                    chave_jog = f"{nome}|{sel}"
                    if chave_jog not in dados["jogadores"]:
                        print("Jogador novo detectado. Escolha a posição:")
                        print("1. Goleiro | 2. Defensor | 3. Meio-campo | 4. Atacante")
                        pos_op = ler_inteiro("Opção: ", 1)
                        pos = {1: "Goleiro", 2: "Defensor", 3: "Meio-campo", 4: "Atacante"}.get(pos_op, "Atacante")
                        dados["jogadores"][chave_jog] = {"posicao": pos, "gols": 0}
                    dados["jogadores"][chave_jog]["gols"] += 1
            print(f"{C_VERDE}Artilharia atualizada!{C_RESET}")


def cadastrar_jogador(dados):
    print(f"\n{C_CIANO}=== CADASTRAR NOVO JOGADOR ==={C_RESET}")
    nome = ler_texto_nao_vazio("Nome do Jogador: ")
    selecao = ler_texto_nao_vazio("Seleção: ")

    if selecao not in dados["selecoes"]:
        print(f"{C_VERMELHO}A seleção '{selecao}' não está cadastrada.{C_RESET}")
        return

    chave = f"{nome}|{selecao}"
    if chave in dados["jogadores"]:
        print(f"{C_VERMELHO}Jogador já cadastrado nesta seleção.{C_RESET}")
        return

    print("Selecione a Posição:\n1. Goleiro | 2. Defensor | 3. Meio-campo | 4. Atacante")
    pos_op = ler_inteiro("Opção: ", 1)
    posicao = {1: "Goleiro", 2: "Defensor", 3: "Meio-campo", 4: "Atacante"}.get(pos_op, "Atacante")
    gols = ler_inteiro("Gols iniciais: ")

    dados["jogadores"][chave] = {"posicao": posicao, "gols": gols}
    print(f"{C_VERDE}Jogador '{nome}' cadastrado com sucesso!{C_RESET}")


def visualizar_classificacao(dados):
    print(f"\n{C_CIANO}=== CLASSIFICAÇÃO DOS GRUPOS ==={C_RESET}")
    for gp_nome, selecoes_grupo in sorted(dados["grupos"].items()):
        print(f"\nGrupo {gp_nome}\n" + "-" * 45)
        print(f"{'Seleção':<15} | {'P':<3} | {'J':<3} | {'V':<3} | {'GP':<3} | {'SG':<3}")
        print("-" * 45)

        tabela = []
        for sel in selecoes_grupo:
            s_info = dados["selecoes"][sel]
            tabela.append((sel, s_info["pontos"], s_info["jogos_jogados"], s_info["vitorias"], s_info["gols_marcados"], s_info["saldo_gols"]))

        # Ordenação oficial: Pontos -> Saldo de Gols -> Gols Marcados
        tabela_ord = sorted(tabela, key=lambda x: (x[1], x[5], x[4]), reverse=True)

        for sel, pts, j, v, gp, sg in tabela_ord:
            print(f"{sel:<15} | {pts:<3} | {j:<3} | {v:<3} | {gp:<3} | {sg:<3}")
        print("-" * 45)


def buscar_selecao(dados):
    print(f"\n{C_CIANO}=== CONSULTAR SELEÇÃO ==={C_RESET}")
    sel = ler_texto_nao_vazio("Nome da seleção: ")

    if sel not in dados["selecoes"]:
        print(f"{C_VERMELHO}Seleção não encontrada.{C_RESET}")
        return

    info = dados["selecoes"][sel]
    print(f"\nFicha de {sel} (Grupo {info['grupo']}):")
    print(f"Pontos: {info['pontos']} | Jogos: {info['jogos_jogados']}")
    print(f"Vitórias: {info['vitorias']} | Empates: {info['empates']} | Derrotas: {info['derrotas']}")
    print(f"Gols Marcados: {info['gols_marcados']} | Sofridos: {info['gols_sofridos']} | Saldo: {info['saldo_gols']}")

    print("\nElenco:")
    encontrou = False
    for chave, jog_info in dados["jogadores"].items():
        j_nome, j_sel = chave.split("|")
        if j_sel == sel:
            print(f"- {j_nome} ({jog_info['posicao']}) - {jog_info['gols']} gol(s)")
            encontrou = True
    if not encontrou:
        print("Nenhum jogador cadastrado.")


def exibir_artilharia(dados):
    print(f"\n{C_CIANO}=== ARTILHARIA ==={C_RESET}")
    ranking = []
    for chave, jog_info in dados["jogadores"].items():
        if jog_info["gols"] > 0:
            nome, sel = chave.split("|")
            ranking.append((nome, sel, jog_info["gols"]))

    if not ranking:
        print("Nenhum gol registrado.")
        return

    ranking_ord = sorted(ranking, key=lambda x: x[2], reverse=True)
    print(f"{'Jogador':<20} | {'Seleção':<15} | {'Gols':<4}")
    print("-" * 45)
    for nome, sel, gols in ranking_ord:
        print(f"{nome:<20} | {sel:<15} | {gols:<4}")


def simular_partida(dados):
    print(f"\n{C_CIANO}=== SIMULAR PARTIDA ALEATÓRIA ==={C_RESET}")
    lista_sel = list(dados["selecoes"].keys())
    mandante = random.choice(lista_sel)
    visitante = random.choice(lista_sel)

    while mandante == visitante:
        visitante = random.choice(lista_sel)

    gm = random.choices([0, 1, 2, 3, 4], weights=[25, 40, 20, 10, 5])[0]
    gv = random.choices([0, 1, 2, 3, 4], weights=[30, 40, 18, 9, 3])[0]

    chave = f"{mandante}|{visitante}"
    dados["partidas"][chave] = {"gols_mandante": gm, "gols_visitante": gv}
    atualizar_tabela(dados["selecoes"], mandante, visitante, gm, gv)

    print(f"Resultado Simulado: {C_VERDE}{mandante} {gm} x {gv} {visitante}{C_RESET}")
    print("Classificação e estatísticas atualizadas automaticamente!")


def main():
    dados = carregar_dados()
    print(f"{C_VERDE}Dados carregados com sucesso!{C_RESET}")

    while True:
        print(f"\n{C_AMARELO}╔════ SISTEMA COPA DO MUNDO ════╗{C_RESET}")
        print("║ 1. Ver Classificação dos Grupos ║")
        print("║ 2. Buscar Dados de uma Seleção  ║")
        print("║ 3. Ver Ranking de Artilharia    ║")
        print("║ 4. Registrar Resultado de Jogo  ║")
        print("║ 5. Cadastrar Novo Jogador       ║")
        print("║ 6. Simular Partida Aleatória    ║")
        print("║ 0. Salvar e Sair                ║")
        print(f"{C_AMARELO}╚═════════════════════════════════╝{C_RESET}")

        opcao = ler_inteiro("Opção: ")

        if opcao == 0:
            salvar_dados(dados)
            print(f"{C_VERDE}Dados salvos. Até logo!{C_RESET}")
            break
        elif opcao == 1:
            visualizar_classificacao(dados)
        elif opcao == 2:
            buscar_selecao(dados)
        elif opcao == 3:
            exibir_artilharia(dados)
        elif opcao == 4:
            registrar_partida(dados)
            salvar_dados(dados)
        elif opcao == 5:
            cadastrar_jogador(dados)
            salvar_dados(dados)
        elif opcao == 6:
            simular_partida(dados)
            salvar_dados(dados)
        else:
            print(f"{C_VERMELHO}Opção inválida!{C_RESET}")


if __name__ == "__main__":
    main()
