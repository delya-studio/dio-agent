# 🛡️ DIO Agent — Especialização em Cibersegurança (AppSec & Análise de Vulnerabilidades)

Este projeto é uma evolução do **DIO Agent** desenvolvida como Projeto Final do bootcamp **Santander - Cibersegurança do Zero à Prática**.

## 🎯 Especialização Criada e Motivação
O agente foi especializado para atuar como um mentor de **Cibersegurança Defensiva**, evitando respostas genéricas e conduzindo análises estruturadas com foco em **Impacto, Probabilidade, Severidade, Tríade CIA e MITRE ATT&CK**, sempre exigindo compreensão do contexto antes de sugerir comandos ou correções.

## 📂 Arquivos Criados e Alterados
* `skills/vulnerability-analysis/SKILL.md`: Roteiro comportamental da skill com regras defensivas, perguntas obrigatórias de contexto e template padronizado de relatório de risco.
* `skills/vulnerability-analysis/README.md`: Documentação explicativa da nova habilidade.
* `agent/knowledge/security-basics.md`: Base de conhecimento com definições de vulnerabilidade, ameaça, risco, tríade CIA e boas práticas de desenvolvimento seguro.
* `agent/persona.md`: Adição de diretrizes de postura profissional em segurança da informação.
* `AGENTS.md`: Registro da skill `vulnerability-analysis` na tabela oficial do agente.
* `examples/app.py`: Exemplo prático comparando código vulnerável a SQL Injection e sua versão mitigada com consultas parametrizadas.

## 🚀 Melhoria Implementada
Foi adotado um **formato padronizado de saída para análise de risco** (Impacto, Probabilidade, Severidade e referência ao MITRE ATT&CK), permitindo comparar diferentes cenários de vulnerabilidade de forma consistente, além da inclusão de exemplos práticos de código vulnerável vs. corrigido (`examples/app.py`).

## ▶️ Como Rodar no Harness (Hermes / VS Code)
1. Clone este repositório:
   ```bash
   git clone https://github.com
   cd dio-agent
   ```
2. Abra o terminal na raiz da pasta do projeto (`dio-agent`) e execute o harness configurado (ex.: `hermes`).
3. Solicite uma análise de segurança ou descreva um cenário de infraestrutura para acionar automaticamente a skill `vulnerability-analysis`.

---
