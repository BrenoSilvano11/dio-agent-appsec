# Evidências

Aqui ficam as provas de que a especialização funciona.

## Já incluído (geradas a partir de execuções reais)

| Arquivo | O que mostra |
|---------|--------------|
| `01-demo-vulneravel.png` | A injeção de SQL burla o login na versão vulnerável |
| `02-demo-corrigido.png` | As mesmas entradas barradas na versão corrigida |
| `03-testes-automatizados.png` | Os 6 testes passando |
| `teste-automatizado.txt` | Saída em texto de `python lab/testes/test_login.py` |

## Prints para você adicionar (conversa com o agente)

Rode o agente (veja o `README.md` da raiz), tire os prints e salve nesta pasta:

| Arquivo sugerido | O que mostrar |
|------------------|---------------|
| `04-analise-app-py.png` | O agente analisando `lab/vulneravel/app.py`: falha, exploração e técnica MITRE ATT&CK |
| `05-perguntas-de-contexto.png` | O agente perguntando o contexto antes de sugerir comando (servidor Ubuntu de laboratório) |
| `06-chat-generico.png` | A mesma pergunta num chat genérico, para comparar |

Depois, descomente as linhas de imagem na seção "Evidências" do `README.md` da raiz.
