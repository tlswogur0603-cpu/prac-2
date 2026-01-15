from http.server import HTTPServer, BaseHTTPRequestHandler

class MyHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)

        self.send_header('content-type', 'text/html; charset=utf-8')
        self.end_headers()

        message = """<div><h1>안녕하세요 서버입니다.</h1><div>
                <ul>
                    <li>안녕</li>
                    <li>하세요</li>
                    <li>서버</li>
                </ul>
            """
        self.wfile.write(message.encode('utf-8'))

host = 'localhost'
port = 8000

server = HTTPServer((host, port), MyHandler)
print(f"서버가 시작됨. http://{host}:{port} 로 접속")
print("종료 ctrl + c")

try:
    server.serve_forever()
except KeyboardInterrupt:
    print("종료함")
    server.server_close()