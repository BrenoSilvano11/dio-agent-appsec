# Fundamentos de segurança

Base de conhecimento usada pela skill `skills/vulnerability-analysis/SKILL.md`. Leia este arquivo antes de qualquer análise de segurança.

## Quatro palavras que se confundem

| Termo | O que é | Exemplo |
|-------|---------|---------|
| **Vulnerabilidade** | Uma fraqueza no sistema, no código ou na configuração | Login que monta o SQL juntando o texto digitado |
| **Ameaça** | Algo ou alguém que pode se aproveitar da fraqueza | Uma pessoa mal-intencionada na internet |
| **Exploração** | O ato de aproveitar a vulnerabilidade | Digitar uma entrada que muda a consulta |
| **Risco** | A chance de a ameaça explorar a vulnerabilidade, combinada com o dano que isso causa | Alta chance de acesso indevido a dados de clientes |

Fórmula de bolso: **risco = probabilidade × impacto**. Uma vulnerabilidade sozinha não é um risco: depende do contexto. A mesma falha é grave num sistema exposto na internet com dados reais e pequena num laboratório isolado com dados fictícios.

## A tríade CID (confidencialidade, integridade e disponibilidade)

Em inglês, CIA. Toda análise de impacto pergunta qual das três é afetada.

- **Confidencialidade:** só quem deve ver, vê. Quebra: vazamento de dados.
- **Integridade:** a informação não é alterada indevidamente. Quebra: alguém muda um valor ou um registro.
- **Disponibilidade:** o sistema funciona quando é preciso. Quebra: serviço fora do ar.

Uma mesma falha pode afetar mais de uma. Diga quais e justifique.

## Impacto, probabilidade e severidade

- **Impacto:** o dano se acontecer (Baixo, Médio, Alto).
- **Probabilidade:** quão provável é acontecer, dado o contexto (Baixa, Média, Alta). Considere exposição, facilidade de exploração e quem tem acesso.
- **Severidade:** a combinação dos dois (Baixa, Média, Alta, Crítica). A matriz didática está no `SKILL.md`.

Para pontuação formal existe o **CVSS**, escala de 0 a 10: Nenhuma (0,0), Baixa (0,1 a 3,9), Média (4,0 a 6,9), Alta (7,0 a 8,9) e Crítica (9,0 a 10,0).

## Referências que o agente cita

- **CWE (Common Weakness Enumeration):** catálogo de tipos de falha. Ex.: CWE-89 é a injeção de SQL.
- **CVE (Common Vulnerabilities and Exposures):** identificador de uma vulnerabilidade específica e conhecida em um produto. Não invente CVE.
- **OWASP Top 10:** lista das categorias mais críticas de risco em aplicações web. Injeção é uma delas.
- **MITRE ATT&CK:** catálogo de táticas e técnicas de atacantes. Ex.: T1190 (Exploit Public-Facing Application), da tática Initial Access, descreve explorar uma falha em aplicação exposta. Cite só quando houver correspondência real.

## Exemplo guia: injeção de SQL

- **Causa:** o código junta a entrada do usuário ao texto da consulta, e o banco não distingue dado de comando.
- **Efeito:** quem digita pode alterar a lógica da consulta (por exemplo, entrar sem conhecer a senha).
- **Impacto típico:** confidencialidade e integridade (acesso e alteração de dados).
- **Correção principal:** **consulta parametrizada**, em que o comando e os dados seguem separados para o banco.
- **Defesas em camadas:** validar a entrada, menor privilégio na conta do banco, não mostrar erros internos ao usuário, guardar senhas com hash e sal, limitar tentativas de login e registrar eventos.

## Boas práticas gerais

1. **Menor privilégio:** cada pessoa, processo e conta recebe só o acesso de que precisa.
2. **Defesa em profundidade:** várias camadas, para que uma falha não derrube tudo.
3. **Nunca confie na entrada:** tudo que vem de fora é dado não confiável.
4. **Mantenha tudo atualizado:** sistema, bibliotecas e imagens.
5. **Reduza a superfície de ataque:** desligue serviços e portas que não usa.
6. **Segredos fora do código:** senhas, tokens e chaves não vão para o repositório.
7. **Registre e monitore:** sem logs, ninguém percebe nem investiga um incidente.
8. **Tenha backup e teste a restauração.**
9. **Falhe de forma segura:** na dúvida, negue o acesso e não vaze detalhes no erro.
10. **Valide a correção:** corrigir sem testar de novo é só esperança.

## Limites éticos

- Só se testa o que é seu ou o que tem autorização por escrito para testar.
- Laboratório significa ambiente isolado, com dados fictícios.
- Segurança aqui é aprendizado defensivo: entender a falha para corrigi-la.
