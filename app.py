from http.server import BaseHTTPRequestHandler, HTTPServer

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        # Отправляем успешный статус 200
        self.send_response(200)
        # Говорим браузеру, что отдаем HTML с кодировкой UTF-8
        self.send_header('Content-type', 'text/html; charset=utf-8')
        self.end_headers()
        
        # Наш HTML-ответ
        html = """
        <!DOCTYPE html>
        <html>
        <head><title>DevOps Server</title></head>
        <body style="background-color: #1e1e1e; color: #4ec9b0; font-family: monospace; text-align: center; padding-top: 50px;">
            <h1>Hello, DevOps!</h1>
            <p>Этот сервер работает на Python внутри Docker-контейнера.</p>
        </body>
        </html>
        """
        self.wfile.write(html.encode('utf-8'))

if __name__ == '__main__':
    port = 8080
    server = HTTPServer(('0.0.0.0', port), Handler)
    print(f"Сервер запущен на порту {port}...")
    server.serve_forever()
