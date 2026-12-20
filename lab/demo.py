"""Demonstração: mesma entrada maliciosa contra a versão vulnerável e a corrigida.

Uso (na raiz do projeto):
    python lab/demo.py vulneravel
    python lab/demo.py corrigido
"""
import importlib.util
import sys
from pathlib import Path

LAB = Path(__file__).resolve().parent
versao = sys.argv[1] if len(sys.argv) > 1 else "vulneravel"
spec = importlib.util.spec_from_file_location("app", LAB / versao / "app.py")
app = importlib.util.module_from_spec(spec)
spec.loader.exec_module(app)

conn = app.criar_banco()
tentativas = [
    ("ana", "ana-lab-123", "login legítimo"),
    ("ana", "senha-errada", "senha errada"),
    ("admin' --", "qualquer-coisa", "entrada maliciosa 1"),
    ("x", "' OR '1'='1", "entrada maliciosa 2"),
]
print(f"== lab/{versao}/app.py ==")
for usuario, senha, rotulo in tentativas:
    r = app.login(conn, usuario, senha)
    status = f"ACESSO CONCEDIDO ({r[0]}, {r[1]})" if r else "acesso negado"
    print(f"[{rotulo}] usuario={usuario!r} senha={senha!r}\n   -> {status}")
