#!/usr/bin/env python3
"""
Simple HTTP server for serving Project A (Incompatible version)
"""
import http.server
import socketserver
import os
import sys

class MyHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        """Log requests"""
        sys.stderr.write("[%s] %s\n" % (self.log_date_time_string(), format % args))

PORT = 8000
PROJECT_DIR = os.path.dirname(os.path.abspath(__file__))
SRC_DIR = os.path.join(PROJECT_DIR, 'src')

os.chdir(SRC_DIR)

Handler = MyHTTPRequestHandler

try:
    with socketserver.TCPServer(("", PORT), Handler) as httpd:
        print(f"Server running at http://localhost:{PORT}")
        print(f"Serving from: {SRC_DIR}")
        print("Press Ctrl+C to stop")
        httpd.serve_forever()
except KeyboardInterrupt:
    print("\nServer stopped")
    sys.exit(0)
except OSError as e:
    print(f"Error: {e}")
    sys.exit(1)
