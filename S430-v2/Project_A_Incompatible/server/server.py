#!/usr/bin/env python3
import http.server
import socketserver
import os

PORT = 8000
DIRECTORY = os.path.join(os.path.dirname(__file__), '..', 'src')

class CORSRequestHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header('Access-Control-Allow-Origin', '*')
        super().end_headers()

if __name__ == '__main__':
    os.chdir(DIRECTORY)
    with socketserver.TCPServer(('', PORT), CORSRequestHandler) as httpd:
        print('Serving at port', PORT, 'from', DIRECTORY)
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print('\nServer stopped')
