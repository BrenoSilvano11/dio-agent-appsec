# Como montar e publicar o repositório

Este projeto é uma camada sobre o repositório base do DIO Agent. Para publicar o repositório completo na sua conta:

1. Baixe o base: `git clone https://github.com/digitalinnovationone/dio-agent.git dio-agent-seguranca`
2. Extraia o ZIP deste projeto **por cima** da pasta clonada (aceite substituir arquivos). Isso adiciona `skills/vulnerability-analysis/`, `agent/knowledge/security-basics.md`, `lab/`, `docs/`, `patches/`, `scripts/`, `LICENSE` e o `README.md` da especialização.
3. Na pasta do projeto, aplique as alterações em `agent/persona.md` e `AGENTS.md`:
   `python scripts/aplicar_especializacao.py .`
4. Confira o checklist: `python scripts/verificar_entrega.py .`
5. Rode os testes do laboratório: `python lab/testes/test_login.py`
6. Troque `[SEU NOME]` no `LICENSE` e, no `README.md`, o `SEU-USUARIO` pelo seu usuário do GitHub.
7. Crie um repositório **público** na sua conta, com nome em minúsculas e sem acento (por exemplo `dio-agent-seguranca`), sem README inicial.
8. Publique:
   ```
   git remote set-url origin https://github.com/SEU-USUARIO/dio-agent-seguranca.git
   git add .
   git commit -m "feat: especializacao em analise de vulnerabilidades"
   git push -u origin main
   ```
9. Abra o agente, gere os prints (veja `docs/evidencias/README.md`), salve na pasta e faça um novo commit.
10. Envie o link do **repositório** (não de um arquivo dentro dele).
