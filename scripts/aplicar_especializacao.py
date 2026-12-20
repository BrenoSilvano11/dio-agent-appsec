#!/usr/bin/env python3
"""Aplica a especialização de segurança sobre uma cópia do DIO Agent.

Faz duas alterações, de forma idempotente (pode rodar mais de uma vez):
  1. Acrescenta o trecho de persona ao final de agent/persona.md.
  2. No AGENTS.md, acrescenta o item de conhecimento e a linha na tabela de skills.

Uso, na raiz do projeto:
    python scripts/aplicar_especializacao.py .
"""
import sys
from pathlib import Path

INICIO = "<!-- especializacao-seguranca:inicio -->"
FIM = "<!-- especializacao-seguranca:fim -->"

LINHA_CONHECIMENTO = (
    "- `agent/knowledge/security-basics.md`: conceitos de segurança (vulnerabilidade, ameaça, "
    "risco, tríade CID, severidade) e boas práticas. Leia antes de qualquer análise de segurança."
)
LINHA_SKILL = (
    "| Análise de vulnerabilidades | quer revisar código, configuração ou servidor de laboratório, "
    "entender o risco e corrigir uma falha de segurança | `skills/vulnerability-analysis/SKILL.md` |"
)


def aplicar_persona(raiz):
    persona = raiz / "agent" / "persona.md"
    trecho = (raiz / "patches" / "persona-trecho.md").read_text(encoding="utf-8").strip()
    if not persona.exists():
        print(f"ERRO: {persona} não existe. Rode o script na raiz do DIO Agent.")
        return False
    texto = persona.read_text(encoding="utf-8")
    if INICIO in texto:
        print("persona.md: trecho já presente, nada a fazer.")
        return True
    if not texto.endswith("\n"):
        texto += "\n"
    texto += f"\n{INICIO}\n{trecho}\n{FIM}\n"
    persona.write_text(texto, encoding="utf-8")
    print("persona.md: trecho acrescentado.")
    return True


def aplicar_agents(raiz):
    agents = raiz / "AGENTS.md"
    if not agents.exists():
        print(f"ERRO: {agents} não existe. Rode o script na raiz do DIO Agent.")
        return False
    linhas = agents.read_text(encoding="utf-8").splitlines()
    texto = "\n".join(linhas)

    if "agent/knowledge/security-basics.md" in texto:
        print("AGENTS.md: item de conhecimento já presente.")
    else:
        indices = [i for i, l in enumerate(linhas) if l.startswith("- `agent/knowledge/")]
        if not indices:
            print("ERRO: não achei a lista de conhecimento no AGENTS.md. Use patches/agents-md-linhas.md.")
            return False
        linhas.insert(indices[-1] + 1, LINHA_CONHECIMENTO)
        print("AGENTS.md: item de conhecimento acrescentado.")

    texto = "\n".join(linhas)
    if "skills/vulnerability-analysis/SKILL.md" in texto:
        print("AGENTS.md: linha da skill já presente.")
    else:
        try:
            secao = next(i for i, l in enumerate(linhas) if l.strip() == "## Skills")
            inicio_tabela = next(i for i in range(secao, len(linhas)) if linhas[i].startswith("|"))
        except StopIteration:
            print("ERRO: não achei a tabela de skills no AGENTS.md. Use patches/agents-md-linhas.md.")
            return False
        fim_tabela = inicio_tabela
        while fim_tabela + 1 < len(linhas) and linhas[fim_tabela + 1].startswith("|"):
            fim_tabela += 1
        linhas.insert(fim_tabela + 1, LINHA_SKILL)
        print("AGENTS.md: linha da skill acrescentada na tabela.")

    agents.write_text("\n".join(linhas) + "\n", encoding="utf-8")
    return True


def main():
    raiz = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    ok = aplicar_persona(raiz) and aplicar_agents(raiz)
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
