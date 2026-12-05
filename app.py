from http.server import BaseHTTPRequestHandler, HTTPServer


class AppHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/health":
            self.send_response(200)
            self.end_headers()
            self.wfile.write(b'{"status": "ok"}')

        elif self.path == "/version":
            self.send_response(200)
            self.end_headers()
            self.wfile.write(b'{"version": "1.0"}')

        else:
            self.send_response(404)
            self.end_headers()
            self.wfile.write(b'Not Found')


if __name__ == "__main__":
    server = HTTPServer(("0.0.0.0", 8000), AppHandler)
    print("Server running on port 8000")
    server.serve_forever()