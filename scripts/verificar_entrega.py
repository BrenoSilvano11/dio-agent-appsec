#!/usr/bin/env python3
"""Confere o checklist de entrega do desafio antes de publicar.

Uso, na raiz do projeto:
    python scripts/verificar_entrega.py .
"""
import re
import sys
from pathlib import Path

problemas = []


def checar(condicao, mensagem):
    print(("OK    " if condicao else "FALHA ") + mensagem)
    if not condicao:
        problemas.append(mensagem)


def existe_com_conteudo(caminho):
    if caminho.is_dir():
        return any(caminho.iterdir())
    return caminho.is_file() and caminho.stat().st_size > 0


def main():
    raiz = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()

    skill = raiz / "skills" / "vulnerability-analysis" / "SKILL.md"
    checar(skill.is_file(), "skills/vulnerability-analysis/SKILL.md existe")
    if skill.is_file():
        m = re.match(r"^---\n(.*?)\n---", skill.read_text(encoding="utf-8"), re.S)
        cabecalho = m.group(1) if m else ""
        checar(re.search(r"^name: \S+", cabecalho, re.M) is not None, "SKILL.md tem 'name' no cabeçalho")
        checar(re.search(r"^description: \S+", cabecalho, re.M) is not None, "SKILL.md tem 'description' no cabeçalho")
    checar(existe_com_conteudo(raiz / "skills" / "vulnerability-analysis" / "README.md"), "README.md da skill existe e tem conteúdo")
    checar(existe_com_conteudo(raiz / "agent" / "knowledge" / "security-basics.md"), "agent/knowledge/security-basics.md existe e tem conteúdo")

    agents = raiz / "AGENTS.md"
    texto_agents = agents.read_text(encoding="utf-8") if agents.is_file() else ""
    checar("skills/vulnerability-analysis/SKILL.md" in texto_agents, "skill aparece na tabela do AGENTS.md")
    checar("agent/knowledge/security-basics.md" in texto_agents, "conhecimento citado no AGENTS.md")

    persona = raiz / "agent" / "persona.md"
    checar(persona.is_file() and "Modo mentor de segurança" in persona.read_text(encoding="utf-8"), "persona.md tem o trecho de segurança")

    readme = raiz / "README.md"
    checar(existe_com_conteudo(readme), "README.md existe e tem conteúdo")
    if readme.is_file():
        texto = readme.read_text(encoding="utf-8")
        texto = re.sub(r"<!--.*?-->", "", texto, flags=re.S)  # ignora trechos comentados
        citados = set()
        for t in re.findall(r"`([^`\s]+)`", texto):
            if "/" in t and re.fullmatch(r"[\w.\-/]+", t) and not t.startswith(("http", "/")):
                citados.add(t)
        for t in re.findall(r"\]\(([^)#\s]+)\)", texto):
            if not t.startswith(("http", "mailto")):
                citados.add(t)
        for t in sorted(citados):
            checar(existe_com_conteudo(raiz / t), f"citado no README e existe com conteúdo: {t}")

    print()
    print("Confira à mão: o repositório é público, está na sua conta, o nome é legível,")
    print("em minúsculas e sem acento, e o link enviado é o do repositório.")
    if problemas:
        print(f"\n{len(problemas)} item(ns) com falha.")
        sys.exit(1)
    print("\nTudo certo nos itens automáticos.")


if __name__ == "__main__":
    main()
