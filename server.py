#!/usr/bin/env python3
"""
Simple HTTP server for Gaming Affiliate Site
Run: python3 server.py
Then access at http://your-vps-ip:8000
"""
import http.server
import socketserver
import os

PORT = 8000
DIRECTORY = "/root/gaming-deals-site"

class MyHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIRECTORY, **kwargs)

if __name__ == "__main__":
    os.chdir(DIRECTORY)
    with socketserver.TCPServer(("", PORT), MyHTTPRequestHandler) as httpd:
        print(f"Serving at http://localhost:{PORT}")
        print(f"Directory: {DIRECTORY}")
        httpd.serve_forever()