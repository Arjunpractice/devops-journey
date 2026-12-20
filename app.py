import os
import psycopg2
from http.server import BaseHTTPRequestHandler, HTTPServer


def get_connection():
    conn = psycopg2.connect(
        host=os.environ["DB_HOST"],
        dbname=os.environ["DB_NAME"],
        user=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"],
    )
    conn.autocommit = True
    return conn


def init_db(conn):
    with conn.cursor() as cur:
        cur.execute("CREATE TABLE IF NOT EXISTS visits (id SERIAL PRIMARY KEY)")


def record_visit(conn):
    with conn.cursor() as cur:
        cur.execute("INSERT INTO visits DEFAULT VALUES")
        cur.execute("SELECT COUNT(*) FROM visits")
        return cur.fetchone()[0]


def format_message(count):
    return f"Visits: {count}\n"


class Handler(BaseHTTPRequestHandler):
    conn = None

    def do_GET(self):
        count = record_visit(Handler.conn)
        self.send_response(200)
        self.end_headers()
        self.wfile.write(format_message(count).encode())


if __name__ == "__main__":
    Handler.conn = get_connection()
    init_db(Handler.conn)
    HTTPServer(("0.0.0.0", 8000), Handler).serve_forever()
