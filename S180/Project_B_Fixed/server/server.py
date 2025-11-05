from http.server import SimpleHTTPRequestHandler, HTTPServer
import os

class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=os.path.join(os.getcwd(),'src'), **kwargs)

    def do_GET(self):
        # Simulate polyfill blocked if query param present
        if 'polyfill_block=1' in self.path and self.path.startswith('/polyfill.js'):
            self.send_error(404, 'polyfill blocked by network')
            return
        return super().do_GET()

if __name__ == '__main__':
    port = 8001
    print(f'Serving HTTP on 0.0.0.0 port {port} (http://localhost:{port}/) ...')
    server = HTTPServer(('0.0.0.0', port), Handler)
    server.serve_forever()
