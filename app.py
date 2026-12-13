import os
import sqlite3
from http.server import BaseHTTPRequestHandler, HTTPServer

db = sqlite3.connect(os.environ.get("DB_PATH", "app.db"))
db.execute("CREATE TABLE IF NOT EXISTS visits (id INTEGER PRIMARY KEY)")

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        with db:
            db.execute("INSERT INTO visits DEFAULT VALUES")
        count = db.execute("SELECT COUNT(*) FROM visits").fetchone()[0]
        self.send_response(200)
        self.end_headers()
        self.wfile.write(f"Visits: {count}\n".encode())

HTTPServer(("0.0.0.0", 8000), Handler).serve_forever()
