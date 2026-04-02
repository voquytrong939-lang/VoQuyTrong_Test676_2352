from http.server import BaseHTTPRequestHandler, HTTPServer

HOST = "localhost"
PORT = 8080

class MyHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/":
            self.send_response(200)
            self.send_header("Content-type", "text/plain")
            self.end_headers()
            self.wfile.write(b"Hello, this is Home Page")
        
        elif self.path == "/admin":
            self.send_response(200)
            self.send_header("Content-type", "text/plain")
            self.end_headers()
            self.wfile.write(b"Welcome to Admin Page")
        
        else:
            self.send_response(404)
            self.end_headers()
            self.wfile.write(b"404 Not Found")

server = HTTPServer((HOST, PORT), MyHandler)
print(f"Server running at http://{HOST}:{PORT}")
server.serve_forever()