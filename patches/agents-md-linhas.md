# Linhas para o AGENTS.md

O script `scripts/aplicar_especializacao.py` faz estas alterações sozinho. Use este arquivo se preferir editar à mão.

## 1. Na seção "Base de conhecimento", acrescente o item

```
- `agent/knowledge/security-basics.md`: conceitos de segurança (vulnerabilidade, ameaça, risco, tríade CID, severidade) e boas práticas. Leia antes de qualquer análise de segurança.
```

## 2. Na tabela da seção "Skills", acrescente a linha

```
| Análise de vulnerabilidades | quer revisar código, configuração ou servidor de laboratório, entender o risco e corrigir uma falha de segurança | `skills/vulnerability-analysis/SKILL.md` |
```

## 3. No final do agent/persona.md, acrescente o conteúdo de patches/persona-trecho.md
