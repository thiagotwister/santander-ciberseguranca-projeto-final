# DIO Agent — Especialização em Cibersegurança

Projeto final do bootcamp de Cibersegurança (Santander / DIO), evoluindo o [DIO Agent](https://github.com/digitalinnovationone/dio-agent) para atuar como um mentor de segurança da informação com foco defensivo.

## Sobre a especialização

Em vez de responder diretamente com comandos ou soluções prontas, o agente foi especializado para pensar como um profissional de segurança:

1. Entender o cenário e pedir contexto antes de agir;
2. Explicar o conceito por trás da vulnerabilidade;
3. Avaliar **impacto**, **probabilidade** e **severidade**;
4. Orientar a investigação e recomendar boas práticas defensivas.

## Arquivos criados e alterados

- `skills/vulnerability-analysis/SKILL.md`: roteiro passo a passo que o agente segue em análises de vulnerabilidade;
- `skills/vulnerability-analysis/README.md`: resumo da skill para leitura humana;
- `agent/knowledge/security-basics.md`: base de conhecimento com vulnerabilidade, ameaça, risco, tríade CID e boas práticas;
- `agent/persona.md`: adição da seção **Especialização em Segurança**;
- `AGENTS.md`: inclusão da skill na tabela de habilidades do agente;
- `lab/`: exemplos de laboratório (`app_vulneravel.py` e `app_corrigido.py`) para demonstrar SQL Injection e a mitigação com consulta parametrizada.

## Como rodar

1. Clone este repositório ou baixe o ZIP:

```bash
git clone https://github.com/thiagotwister/santander-ciberseguranca-projeto-final.git
```

2. Abra um terminal **dentro da pasta do projeto** (onde está o `AGENTS.md`);
3. Inicie o seu harness (ex.: `hermes`) e descreva um cenário de estudo ou código de laboratório.

## Melhoria escolhida

Foi adicionada a skill `vulnerability-analysis` aliada a uma base de conhecimento própria (`security-basics.md`) e ao laboratório prático de SQL Injection (`lab/`). Com isso, o agente deixou de ser apenas um gerador de respostas diretas e passou a conduzir uma análise estruturada de risco (baseada na tríade CID, impacto e probabilidade), validando tanto o código vulnerável quanto a correção com consultas parametrizadas.

## Evidências

### 1. Código vulnerável (`app.py` com SQL Injection)
![Código vulnerável](evidencias/codigo-vulneravel.png)

### 2. Análise de AppSec (CWE-89 e MITRE ATT&CK T1190)
![Análise de AppSec](evidencias/analise-codigo-vulneravel.png)

### 3. Código corrigido (consulta parametrizada + boas práticas)
![Código corrigido](evidencias/codigo-corrigido.png)

### 4. Revalidação após a correção
![Revalidação do SQL Injection](evidencias/analise-codigo-corrigido.png)

### 5. Perguntas de contexto no cenário de laboratório (Ubuntu exposto)
![Cenário Ubuntu exposto](evidencias/teste-dio-agent-atualizado.png)
