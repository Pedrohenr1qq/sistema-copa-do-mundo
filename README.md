# Trabalho Final de Estrutura de Dados (AED) - Copa do Mundo em Dicionários

Este projeto consiste em um sistema compacto e interativo em Python para o gerenciamento, consulta e simulação da Fase de Grupos da Copa do Mundo. A estrutura central é baseada em dicionários (tabelas hash), atendendo a todos os requisitos fundamentais de AED da **UFMA**.

---

## 1. Modelagem dos Dicionários e Escolha de Chaves

Abaixo estão detalhados os dicionários do sistema, suas chaves, valores e justificativas:

### A. Dicionário `grupos` (Dicionário de Listas)
* **Estrutura:** `Dict[str, List[str]]`
* **Chave:** Letra do grupo (ex: `"A"`, `"B"`).
* **Justificativa:** A chave é uma string, que é um tipo de dado imutável (`hashable`) e único por grupo. Ela permite o agrupamento de seleções de maneira direta, facilitando a listagem e visualização da classificação de cada chaveamento.

### B. Dicionário `selecoes` (Dicionário de Dicionários)
* **Estrutura:** `Dict[str, Dict[str, Any]]`
* **Chave:** Nome da seleção (ex: `"Catar"`, `"Holanda"`).
* **Justificativa:** O nome da seleção é único dentro do campeonato e é uma string imutável (`hashable`). Isso garante o acesso e a atualização das estatísticas de qualquer país de forma eficiente com complexidade $O(1)$.

### C. Dicionário `jogadores` (Dicionário de Dicionários com Chave Composta)
* **Estrutura:** `Dict[str, Dict[str, Any]]`
* **Chave:** String composta no formato `"NomeDoJogador|NomeDaSelecao"` (ex: `"Enner Valencia|Equador"`).
* **Justificativa:** A fim de permitir homônimos em seleções diferentes sem colisões de chaves e manter o código enxuto, a chave simula um identificador composto combinando o nome do jogador com seu país separado pelo pipe (`"|"`). Como string, é imutável (`hashable`) e nativamente serializável para JSON.

### D. Dicionário `partidas` (Dicionário de Dicionários com Chave Composta)
* **Estrutura:** `Dict[str, Dict[str, Any]]`
* **Chave:** String composta no formato `"Mandante|Visitante"` (ex: `"Equador|Catar"`).
* **Justificativa:** Como as seleções se enfrentam no máximo uma vez durante a fase de grupos, a string contendo as duas equipes atua como uma chave composta nativa única e imutável (`hashable`), permitindo buscas instantâneas e serialização direta para o arquivo de dados.

---

## 2. Funcionalidades Implementadas

O sistema dispõe de **6 funcionalidades principais**, cobrindo operações de modificação, consulta, análise estatística e recursos autorais:

### Consultas e Análises
1. **Ver Classificação dos Grupos:** Exibe tabelas de cada grupo, ordenadas pelos critérios de desempate da FIFA: Pontos -> Saldo de Gols -> Gols Marcados.
2. **Buscar Dados de uma Seleção:** Localiza uma seleção no dicionário, exibindo sua ficha estatística e o elenco de jogadores cadastrados.
3. **Ver Ranking de Artilharia:** Exibe um ranking dinâmico de todos os jogadores que marcaram gols no campeonato.

### Modificações de Dados
4. **Registrar Resultado de Jogo:** Registra o resultado de uma partida e atualiza os gols marcados, sofridos, saldo de gols, pontos, vitórias, derrotas e empates das seleções. Também permite atribuir gols aos respectivos jogadores, cadastrando-os na hora caso não existam no sistema.
5. **Cadastrar Novo Jogador:** Cadastra um jogador com nome, seleção (validando sua existência) e posição.

### Recursos Especiais / Desafios Extras
6. **Simular Partida Aleatória (Autoral):** Simula um placar aleatório coerente para um confronto selecionado, recalculando a tabela de classificação instantaneamente.
* **Persistência de Dados (JSON):** Salva o progresso automaticamente no arquivo `dados_copa.json` ao encerrar e o recarrega ao iniciar.

---

## 3. Como Executar o Programa

O projeto requer **Python 3** instalado e não necessita de nenhuma biblioteca externa.

1. Abra o terminal na pasta do projeto.
2. Execute o comando:
   ```bash
   python3 sistema_copa.py
   ```
3. Utilize o menu interativo digitando os números correspondentes às opções.

---

## 4. Relatório de Uso de IA
### 1. Quais ferramentas de IA foram utilizadas?
Foi utilizada a inteligência artificial generativa **Gemini 3.5 Flash** através da plataforma **Antigravity CLI** em modo pair programming.

### 2. Para quais finalidades a IA foi utilizada?
A IA foi utilizada por meio do pair programming para arquitetar e estruturar o sistema, alem de propor a simplificação das chaves compostas (evitando tuplas complexas), automatizar a escrita das funções utilitárias de terminal e redigir o relatório.

### 3. Quais partes do trabalho tiveram apoio da IA?
* **Modelagem:** Concepção da chave string composta `"Jogador|Selecao"` para manter a segurança contra duplicados e permitir persistência direta.

### 4. Quais partes foram escritas, modificadas, testadas ou decididas por você?
* **Decisão do Recorte:** Foco na Fase de Grupos da Copa com 8 seleções nos grupos A e B usando dados da copa de 2022.
* **Validação de Entrada:** Testes intensivos inserindo valores inválidos para garantir que o script não quebra.

### 5. Que respostas da IA foram aceitas, adaptadas ou rejeitadas?
* **Aceita:** A indicação de usar a string com separador pipe (`"|"`) diretamente em memória, em vez de tuplas que exigiam conversão.
* **Rejeitada:** Sugestão inicial de remover o simulador autoral, optando por mantê-lo, pois enriquece a variedade de funcionalidades exigida no edital.

### 6. Que erros, limitações ou sugestões inadequadas foram identificadas nas respostas da IA?
A primeira versão sugerida pela IA continha tuplas em memória como chaves que geravam falhas de serialização no JSON. A solução definitiva de strings compostas `"Mandante|Visitante"` simplificou o código e sanou o problema.

### 7. O que você aprendeu ao desenvolver o trabalho?
A importância de simplificar a modelagem de dados: nem sempre a estrutura mais complexa (como tuplas) é a melhor escolha quando a persistência externa (JSON) é simples. Usar strings formatadas como chaves de tabela hash resolveu de maneira enxuta tanto a unicidade de chaves quanto a portabilidade dos dados.