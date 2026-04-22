import http.server # Para criar o servidor HTTP
import socketserver # Conexão TCP
import json # Para converter texto do Front em dicionário 
import subprocess # Criar o processo para executar o código
import sys 
import os # Para manipular caminhos de arquivo (Pasta IDE)
from io import BytesIO

PORT = 6543 # Porta padrão do enunciado

class PythonExecutorHandler(http.server.SimpleHTTPRequestHandler): # Para lidar com as requisições HTTP
    def translate_path(self, path):
        # Redireciona requisições para a pasta IDE
        if path == '/' or path == '/IDE':
            return os.path.join(os.path.dirname(__file__), '..', 'IDE', 'index.html')
        return os.path.join(os.path.dirname(__file__), '..', 'IDE', path.lstrip('/'))
    
    # Se o metodo for POST
    def do_POST(self):
        if self.path == '/execute':
            # Lê o conteúdo da requisição
            content_length = int (self.headers['Content-Length'])
            # Lê a quantidade de bytes do conteúdo da requisição
            post_data = self.rfile.read(content_length)

            try:
                data = json.loads(post_data) # Converte o conteúdo da requisição de JSON para dicionário Python
                userCode = data.get('code', '') # Obtém o código do usuário a partir do dicionário, se não existir retorna string vazia
                
                print("Recebido código para execução:")
                print(userCode)

                # Execução do código
                resultado = subprocess.run( # Utilizei o subprocess.run para executar o código por questões de segurança 
                    [sys.executable, '-c', userCode], # Executa o código Python passado pelo usuário sys.executable -> python3 '-c' -> código passado como string
                    capture_output=True, # Capturar a saída do código (Erros, prints...)
                    text=True,
                    timeout=5 # Limite de tempo para execução evitar que o código fique rodando para sempre (ex: while True)
                )

                response = {
                    "output": resultado.stdout, # Saída do código
                    "error": resultado.stderr # Log de erro do código
                }

                status_code = 200
            except subprocess.TimeoutExpired:
                response = {
                    "output": "",
                    "error": "Tempo de execução excedido.",
                }
                status_code = 200
            except Exception as e:
                response = {
                    "error": str(e)
                }
                status_code = 500
            
            # Enviar resposta JSON
            self.send_response(status_code)
            self.send_header('Content-Type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*') # Para permitir que o Front acesse a resposta do Back, mesmo estando em domínios diferentes (CORS)
            self.end_headers()
            self.wfile.write(json.dumps(response).encode('utf-8')) # Envia a resposta para o Front em formato JSON utf-8
    
    # Para lidar com as requisições OPTIONS, que são usadas pelo navegador para verificar se o servidor aceita requisições de outros domínios (CORS)
    # Antes dessa função o navegador estava bloqueando as requisições do Front para o Back, por causa do CORS, mas agora com essa função o navegador vai aceitar as requisições do Front para o Back, mesmo estando em domínios diferentes
    def do_OPTIONS(self):
        # Responde às preflight requests do navegador
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'POST, GET, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()

if __name__ == "__main__":
    # Permite reutilização rápida da porta (evita erro "Address already in use")
    socketserver.TCPServer.allow_reuse_address = True
    with socketserver.TCPServer(("", PORT), PythonExecutorHandler) as httpd: # Cria o servidor TCP na porta definida, usando o handler definido para lidar com as requisições
        print(f"✅ Servidor rodando em: http://localhost:{PORT}")
        print("Pressione Ctrl+C para encerrar.")
        try:
            httpd.serve_forever() # Inicia o servidor e mantém ele rodando para atender as requisições, até que seja interrompido (ex: Ctrl+C)
        except KeyboardInterrupt:
            print("\nServidor finalizado.")