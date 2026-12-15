#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from http.server import HTTPServer, SimpleHTTPRequestHandler
import json
import threading
import time

class RadioHandler(SimpleHTTPRequestHandler):
    current_song = {
        'artist': 'Adrian Conerth',
        'song': 'Colinda de Crăciun'
    }

    def do_GET(self):
        # API endpoint for current song
        if self.path == '/api/current-song':
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            self.wfile.write(json.dumps(RadioHandler.current_song).encode())
            return

        # Serve static files
        super().do_GET()

    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, OPTIONS')
        self.end_headers()

def rotate_playlist():
    """Rotate through playlist every 10 seconds"""
    playlist = [
        {'artist': 'Adrian Conerth', 'song': 'Colinda de Crăciun'},
        {'artist': 'Winter Choir', 'song': 'Noaptea Sfântă'},
        {'artist': 'Adrian Conerth', 'song': 'Steaua Sus'},
        {'artist': 'Traditional', 'song': 'Păstorii'},
        {'artist': 'Adrian Conerth', 'song': 'Stea Curată'},
    ]
    idx = 0

    while True:
        RadioHandler.current_song = playlist[idx]
        print(f"Now playing: {playlist[idx]['artist']} - {playlist[idx]['song']}")
        idx = (idx + 1) % len(playlist)
        time.sleep(10)

if __name__ == '__main__':
    # Start playlist rotator in background
    playlist_thread = threading.Thread(target=rotate_playlist, daemon=True)
    playlist_thread.start()

    # Start HTTP server
    server = HTTPServer(('127.0.0.1', 8000), RadioHandler)
    print('Server started on http://127.0.0.1:8000')
    server.serve_forever()
