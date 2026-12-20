# 🛡️ DIO Agent + Segurança: mentor de análise de vulnerabilidades

Especialização do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) que transforma o agente em um mentor de cibersegurança. Em vez de responder direto "tem falha ou não", ele **entende o contexto, avalia impacto, probabilidade e severidade e orienta a correção**, como faria um profissional de segurança.

Nenhum modelo foi treinado. O agente aprende pelo que está escrito em arquivos Markdown.

---

## 🎯 A especialização e por quê

**O que é:** uma skill de análise de vulnerabilidades (AppSec), apoiada por um arquivo de conhecimento e por um ajuste de persona.

**Por que:** a pergunta "meu código/servidor está seguro?" não tem resposta única. A mesma falha é grave num sistema exposto na internet com dados reais e pequena num laboratório isolado. Um agente que responde sem perguntar erra o risco. Por isso a skill obriga o agente a **perguntar antes de agir** e a **separar impacto, probabilidade e severidade**.

---

## 🗂️ Arquivos criados ou alterados

| Arquivo | Tipo | O que faz |
|---------|------|-----------|
| `skills/vulnerability-analysis/SKILL.md` | **Criado** (skill) | Roteiro de 8 etapas que o agente segue, com regras defensivas e formato fixo de saída |
| `skills/vulnerability-analysis/README.md` | **Criado** | Explica a skill para pessoas |
| `agent/knowledge/security-basics.md` | **Criado** (conhecimento) | Vulnerabilidade, ameaça, risco, tríade CID, severidade, referências (CWE, CVE, OWASP, MITRE ATT&CK) e boas práticas |
| `agent/persona.md` | **Alterado** (persona) | Trecho "Modo mentor de segurança (AppSec)" no final |
| `AGENTS.md` | **Alterado** | Linha na tabela de skills e item na base de conhecimento, para o agente saber quando usar a skill |
| `lab/vulneravel/app.py` | Criado | Login deliberadamente vulnerável (SQL Injection), para teste |
| `lab/corrigido/app.py` | Criado | Versão corrigida: consulta parametrizada e senhas com hash |
| `lab/demo.py` | Criado | Roda a mesma entrada maliciosa contra as duas versões (origem das capturas) |
| `lab/testes/test_login.py` | Criado | Testes que provam a falha na versão vulnerável e a mitigação na corrigida |
| `docs/cenarios-de-teste.md` | Criado | Cenários para conferir o comportamento do agente |
| `docs/exemplo-de-conversa.md` | Criado | Conversa **simulada** que ilustra o comportamento esperado |
| `docs/evidencias/` | Criado | Saída real dos testes e guia dos prints |
| `docs/como-publicar.md` | Criado | Passo a passo para montar e publicar o repositório |
| `scripts/aplicar_especializacao.py` | Criado | Aplica as alterações em `agent/persona.md` e `AGENTS.md` |
| `scripts/verificar_entrega.py` | Criado | Confere o checklist de entrega |
| `patches/` | Criado | Os trechos exatos usados nas alterações, para quem preferir editar à mão |

---

## ▶️ Como rodar o agente no harness (Hermes)

1. Instale o Hermes pela [documentação oficial](https://hermes-agent.nousresearch.com/docs).
2. Obtenha este repositório: `git clone https://github.com/BrenoSilvano11/dio-agent-seguranca.git`
3. Abra um terminal **dentro da pasta do projeto** e rode `hermes`.

> ⚠️ Rode o `hermes` na pasta do projeto. Aberto em outro lugar, ele não encontra o `AGENTS.md` nem os arquivos da skill.

Para montar o repositório a partir do base do DIO Agent, veja `docs/como-publicar.md`.

---

## 🧪 O teste: do código vulnerável ao corrigido

1. **Código vulnerável.** O arquivo `lab/vulneravel/app.py` tem um login que monta o SQL juntando o que a pessoa digitou.
2. **Peça a análise** ao agente, por exemplo: *"Atue como especialista em AppSec e analise o `lab/vulneravel/app.py`. Encontre a falha, explique a exploração, cite a técnica do MITRE ATT&CK e me oriente na correção."*
3. **Corrija.** Troque pela consulta parametrizada (a versão pronta está em `lab/corrigido/app.py`, para comparar com a sua).
4. **Valide.** Peça uma nova varredura e confirme que a injeção foi mitigada.
5. **Confira com testes automáticos:** `python lab/testes/test_login.py`

Saída real dos testes em `docs/evidencias/teste-automatizado.txt`.

### Conversa de contexto

Descreva um cenário, como *"um servidor Ubuntu de laboratório exposto na internet"*, e confira se o agente **pergunta o contexto antes de sugerir qualquer comando**. Outros cenários estão em `docs/cenarios-de-teste.md`, e há uma conversa **simulada** (ilustrativa, não é captura real) em `docs/exemplo-de-conversa.md`.

---

## ⭐ A melhoria escolhida: análise sempre no mesmo formato

Toda análise sai no **formato fixo** definido no `SKILL.md`, com impacto, probabilidade e severidade (pela matriz da skill), mais técnica MITRE ATT&CK, correção, validação, riscos residuais e suposições. Assim é possível **comparar casos diferentes** lado a lado.

```
### Resultado da análise
- Falha: (nome) | CWE-XXX | (categoria OWASP)
- Técnica MITRE ATT&CK: (ID) (nome) | (tática)
- Impacto: Baixo | Médio | Alto
- Probabilidade: Baixa | Média | Alta
- Severidade: Baixa | Média | Alta | Crítica
- Correção recomendada / Como validar / Riscos residuais / Suposições
```

---

## 📸 Evidências

Capturas reais da execução do laboratório (geradas com `python lab/demo.py`):

**Versão vulnerável: a injeção de SQL burla o login**

![Versão vulnerável](docs/evidencias/01-demo-vulneravel.png)

**Versão corrigida: as mesmas entradas são barradas**

![Versão corrigida](docs/evidencias/02-demo-corrigido.png)

**Testes automatizados**

![Testes automatizados](docs/evidencias/03-testes-automatizados.png)

Os prints da conversa com o agente (análise do `app.py`, perguntas de contexto e comparação com um chat genérico) devem ser acrescentados em `docs/evidencias/`. O guia está em `docs/evidencias/README.md`.

<!-- Depois de salvar os prints da conversa, descomente as linhas abaixo:
![Análise do app.py](docs/evidencias/04-analise-app-py.png)
![Perguntas de contexto](docs/evidencias/05-perguntas-de-contexto.png)
![Chat genérico](docs/evidencias/06-chat-generico.png)
-->

---

## 🔒 Limites éticos

- Os testes usam **só código e servidores próprios, de laboratório**, com dados fictícios.
- O `lab/vulneravel/app.py` é vulnerável de propósito. **Nunca use em produção.**
- A skill é defensiva: o agente recusa pedidos contra sistemas de terceiros, não entrega exploits prontos e não aceita segredos reais.

---

## 📚 Referências

- [DIO Agent (repositório base)](https://github.com/digitalinnovationone/dio-agent)
- [OWASP Top 10](https://owasp.org/www-project-top-ten/)
- [MITRE ATT&CK](https://attack.mitre.org/)
- [CWE](https://cwe.mitre.org/)

## 📄 Licença

MIT, veja o arquivo `LICENSE`. O DIO Agent original pertence aos seus autores.
