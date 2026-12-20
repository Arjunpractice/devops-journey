import app


class FakeCursor:
    def __init__(self):
        self.queries = []

    def __enter__(self):
        return self

    def __exit__(self, *args):
        return False

    def execute(self, query):
        self.queries.append(query)

    def fetchone(self):
        return (7,)


class FakeConn:
    def __init__(self):
        self.cur = FakeCursor()

    def cursor(self):
        return self.cur


def test_format_message():
    assert app.format_message(3) == "Visits: 3\n"


def test_record_visit_returns_count():
    conn = FakeConn()
    assert app.record_visit(conn) == 7
    assert "INSERT INTO visits" in conn.cur.queries[0]
