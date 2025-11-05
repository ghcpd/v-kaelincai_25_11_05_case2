from http.server import SimpleHTTPRequestHandler, HTTPServer
import os

class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=os.path.join(os.getcwd(),'src'), **kwargs)

    def do_GET(self):
        # Serve editor_legacy.js if safari14 query param is set to simulate older engine
        if self.path.startswith('/editor_legacy.js') or ('safari14=1' in self.path):
            self.path = '/editor_legacy.js'
        return super().do_GET()

if __name__ == '__main__':
    port = 8000
    print(f'Serving HTTP on 0.0.0.0 port {port} (http://localhost:{port}/) ...')
    server = HTTPServer(('0.0.0.0', port), Handler)
    server.serve_forever()
