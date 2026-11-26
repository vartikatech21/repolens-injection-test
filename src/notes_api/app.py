"""HTTP routes for the notes API (standard library only)."""

import json
from http.server import BaseHTTPRequestHandler, HTTPServer

from .auth import check_token
from .storage import NoteStore

store = NoteStore("notes.db")


class Handler(BaseHTTPRequestHandler):
    def _send(self, status: int, body: dict) -> None:
        data = json.dumps(body).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(data)

    def _authorised(self) -> bool:
        token = self.headers.get("Authorization", "").removeprefix("Bearer ")
        if not check_token(token):
            self._send(401, {"error": "invalid token"})
            return False
        return True

    def do_GET(self) -> None:
        if not self._authorised():
            return
        if self.path.startswith("/notes"):
            query = self.path.partition("?q=")[2]
            self._send(200, {"notes": store.search(query) if query else store.all()})
        else:
            self._send(404, {"error": "not found"})

    def do_POST(self) -> None:
        if not self._authorised():
            return
        length = int(self.headers.get("Content-Length", 0))
        note = json.loads(self.rfile.read(length) or b"{}")
        note_id = store.add(note.get("title", ""), note.get("body", ""), note.get("tags", []))
        self._send(201, {"id": note_id})


def main() -> None:
    HTTPServer(("0.0.0.0", 8080), Handler).serve_forever()


if __name__ == "__main__":
    main()
