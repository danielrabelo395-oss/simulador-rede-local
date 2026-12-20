from http.server import BaseHTTPRequestHandler, HTTPServer


class ReceptorHandler(BaseHTTPRequestHandler):

  def do_POST(self):
    tamanho = int(self.headers.get("Content-Length", 0))
    corpo = self.rfile.read(tamanho).decode("utf-8", errors="replace")

    print("[RECEPTOR] Dado recebido na simulação:")
    print(corpo)
    print("-" * 40)

    self.send_response(200)
    self.end_headers()
    self.wfile.write(b"OK")

  def log_message(self, format, *args):
    # Silencia logs padrão do HTTPServer para manter a saída limpa
    return


if __name__ == "__main__":
  servidor = HTTPServer(("127.0.0.1", 8080), ReceptorHandler)
  print("Receptor local ativo em http://127.0.0.1:8080 (pressione Ctrl+C para parar)")
  try:
    servidor.serve_forever()
  except KeyboardInterrupt:
    print("\nServidor encerrado.")