from http.server import BaseHTTPRequestHandler, HTTPServer

HOST = "localhost"
PORT = 8080

class MyHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/":
            self.send_response(200)
            self.send_header("Content-type", "text/html")
            self.end_headers()

            with open("index.html", "rb") as file:
                self.wfile.write(file.read())

        elif self.path == "/admin":
            self.send_response(200)
            self.send_header("Content-type", "text/html")
            self.end_headers()

            with open("admin.html", "rb") as file:
                self.wfile.write(file.read())

        else:
            self.send_response(404)
            self.end_headers()
            self.wfile.write(b"404 Not Found")

server = HTTPServer((HOST, PORT), MyHandler)
print(f"Server running at http://{HOST}:{PORT}")
server.serve_forever()