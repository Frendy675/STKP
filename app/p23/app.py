from http.server import HTTPServer, BaseHTTPRequestHandler
import socket

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        hostname = socket.gethostname()
        pesan = f"Hello World dari container: {hostname}\n"
        self.wfile.write(pesan.encode())

print("Server berjalan di port 8000...")
HTTPServer(("0.0.0.0", 8000), Handler).serve_forever()
