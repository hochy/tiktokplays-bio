#!/usr/bin/env python3
"""
Simple local HTTP server that accepts audio blobs via POST and saves them directly to disk.
"""
import sys
from http.server import HTTPServer, BaseHTTPRequestHandler
from pathlib import Path

SAVE_PATH = Path("/home/jeremy/PhoneShare/text_song_test/captured_audio.m4a")

class AudioReceiverHandler(BaseHTTPRequestHandler):
    def do_POST(self):
        length = int(self.headers.get("Content-Length", 0))
        data = self.rfile.read(length)
        SAVE_PATH.parent.mkdir(parents=True, exist_ok=True)
        SAVE_PATH.write_bytes(data)
        print(f"✅ Successfully received and saved {len(data)} bytes to {SAVE_PATH}", flush=True)
        
        self.send_response(200)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(b'{"status":"ok"}')
        # Shutdown after receiving
        sys.exit(0)

    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.end_headers()

def run_server(port=8999):
    server = HTTPServer(("127.0.0.1", port), AudioReceiverHandler)
    print(f"Listening on port {port} for audio upload...", flush=True)
    server.handle_request()

if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8999
    run_server(port)
