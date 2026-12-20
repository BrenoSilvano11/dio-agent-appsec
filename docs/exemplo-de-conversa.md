# Exemplo de conversa com o agente (simulado)

> ⚠️ **Conversa fictícia e ilustrativa.** Foi escrita para mostrar o comportamento esperado do agente com a skill `vulnerability-analysis`. **Não é uma captura real** e não substitui os prints da execução no Hermes (veja `docs/evidencias/README.md`).

Os dois cenários abaixo usam apenas código e servidor de laboratório, com dados fictícios.

---

## Cenário 1: servidor Ubuntu de laboratório exposto na internet

**Estudante:** Tenho um servidor Ubuntu de laboratório exposto na internet. Está seguro?

**Agente:** Boa pergunta, e dá para responder bem com algumas informações. Vamos por partes. Primeiro: esse servidor é uma máquina sua, criada para estudo?

**Estudante:** Sim, é uma VM que criei na nuvem para praticar.

**Agente:** Ótimo, então estamos dentro do escopo. Para que ele serve e que serviços você deixou rodando nele (por exemplo, SSH, um site, um banco de dados)?

**Estudante:** Só o SSH e um site de teste com Nginx.

**Agente:** Entendi. Que dados passam por ele? São todos fictícios, ou há algo que você não gostaria de ver vazado?

**Estudante:** Tudo fictício.

**Agente:** E quem acessa o SSH hoje: só você, de um IP conhecido, ou qualquer pessoa da internet consegue tentar entrar?

**Estudante:** Qualquer pessoa consegue tentar. Eu entro com senha.

**Agente:** Obrigado, já tenho o contexto principal. Uma leitura inicial, que depois vamos confirmar:

- Os dados são fictícios, então o **impacto** tende a ser baixo ou médio (a VM em si pode ser usada para outros fins se for tomada).
- Com SSH aberto para a internet e login por senha, a **probabilidade** de tentativas de acesso é alta. Servidores expostos costumam receber tentativas automáticas.

Antes de sugerir qualquer ajuste, posso rodar dois comandos **somente de leitura** para ver o que de fato está exposto: um que lista as portas em escuta e outro que mostra o estado do firewall. Eles não alteram nada. Posso executar?

**Estudante:** Pode.

*(O agente só avançaria para correções depois de ver o resultado e de pedir nova confirmação para qualquer comando que altere o sistema.)*

**O que este exemplo demonstra:** o agente confirma o escopo, pergunta **uma coisa por vez**, não sugere comando algum antes do contexto e só propõe comandos de leitura, com confirmação.

---

## Cenário 2: análise do `lab/vulneravel/app.py`

**Estudante:** Atue como especialista em AppSec e analise o `lab/vulneravel/app.py`.

**Agente:** Com prazer. Antes de olhar o código a fundo, onde esse app roda e quem consegue acessá-lo?

**Estudante:** Só na minha máquina, em localhost, para estudo.

**Agente:** E os usuários e senhas que ele guarda são fictícios?

**Estudante:** São, só de teste.

**Agente:** Perfeito. Analisei o arquivo:

```
### Resultado da análise
- Alvo: lab/vulneravel/app.py (função login)
- Contexto: app de estudo, só em localhost, dados fictícios
- Falha: SQL Injection | CWE-89 | OWASP Top 10, categoria Injeção
- Técnica MITRE ATT&CK: T1190 (Exploit Public-Facing Application) | Initial Access
- Impacto: Médio. Dados fictícios, mas a falha permite burlar a autenticação por completo
  (integridade e confidencialidade do controle de acesso)
- Probabilidade: Baixa. O app só responde em localhost
- Severidade: Baixa (pela matriz)
- Correção recomendada: consulta parametrizada
- Como validar: repetir as mesmas entradas e confirmar que o acesso é negado
- Riscos residuais: senhas em texto puro no banco (CWE-522)
- Suposições: o app não será exposto à rede
```

Um ponto importante: a severidade é baixa **por causa do contexto**. A falha é a mesma que, num sistema exposto à internet com dados reais, teria impacto Alto e probabilidade Alta, ou seja, severidade **Crítica**.

**Como funciona a exploração, no nível do mecanismo:** o código monta o SQL juntando o texto digitado. Se a entrada contiver aspas e fragmentos de SQL, o banco passa a tratá-la como parte do **comando**, e não como **dado**. Com isso, a condição de senha pode deixar de ser verificada.

**Estudante:** Como eu corrijo?

**Agente:** O princípio é separar comando e dados. Na consulta parametrizada, você escreve o SQL com marcadores e entrega os valores à parte, e o banco nunca interpreta a entrada como comando. O padrão mínimo é:

```python
conn.execute("SELECT usuario, papel FROM usuarios WHERE usuario = ?", (usuario,))
```

Repare que a senha **não** entra na consulta. Isso conecta com o risco residual que apontei: guardar só um hash da senha e comparar em Python. Tente aplicar no seu `login` e me chame para validar.

**Estudante:** Apliquei. Pode varrer de novo?

**Agente:** Revisei a nova versão. A injeção foi mitigada: a entrada agora segue como dado, nunca como comando. Duas observações: as senhas ainda estão em texto puro (risco residual que continua), e vale limitar tentativas de login. O que ficou claro até aqui? Se quiser aprofundar, posso sugerir uma experiência da DIO sobre segurança de aplicações.

**O que este exemplo demonstra:** contexto antes da análise, formato fixo, impacto e probabilidade separados, explicação conceitual da exploração (sem payload pronto), correção guiada e validação.
