import os
import psycopg2
from http.server import BaseHTTPRequestHandler, HTTPServer

conn = psycopg2.connect(
    host=os.environ["DB_HOST"],
    dbname=os.environ["DB_NAME"],
    user=os.environ["DB_USER"],
    password=os.environ["DB_PASSWORD"]
)

conn.autocommit = True
with conn.cursor() as cur:
    cur.execute("CREATE TABLE IF NOT EXISTS visits (id SERIAL PRIMARY KEY)")


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        with conn.cursor() as cur:
             cur.execute("INSERT INTO visits DEFAULT VALUES")
             cur.execute("SELECT COUNT(*) FROM visits")
             count = cur.fetchone()[0]
        self.send_response(200)
        self.end_headers()
        self.wfile.write(f"Visits: {count}\n".encode())
HTTPServer(("0.0.0.0", 8000), Handler).serve_forever()
