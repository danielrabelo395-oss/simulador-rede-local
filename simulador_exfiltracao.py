from pathlib import Path
import urllib.error
import urllib.request

# Cria um arquivo fictício apenas para o teste local
arquivo_teste = Path("dados_ficticios_teste.txt")
arquivo_teste.write_text("usuario_exemplo=aluno_teste\ntoken_falso=12345-ABCDE\n", encoding="utf-8")

conteudo = arquivo_teste.read_bytes()

requisicao = urllib.request.Request(
    url="http://127.0.0.1:8080",
    data=conteudo,
    method="POST",
    headers={"Content-Type": "text/plain; charset=utf-8"},
)

try:
  with urllib.request.urlopen(requisicao, timeout=3) as resposta:
    print(f"[SIMULADOR] Status da resposta local: {resposta.status}")
except urllib.error.URLError as erro:
  print(f"[SIMULADOR] Falha ao conectar ao receptor local: {erro}")