"""Simple static server for Project A"""
import http.server
import socketserver
import os

PORT = 8001
ROOT = os.path.join(os.path.dirname(__file__), '..', 'src')

class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=ROOT, **kwargs)

if __name__ == '__main__':
    print('Serving Project A at http://localhost:%d' % PORT)
    with socketserver.TCPServer(('', PORT), Handler) as httpd:
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print('Shutting down')
            httpd.server_close()
