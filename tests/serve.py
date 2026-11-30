# Local static server that mimics Cloudflare Pages: /dir/ -> index.html, unknown -> 404.html with status 404
import http.server, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent / "public"
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s, *a, **k): super().__init__(*a, directory=str(ROOT), **k)
    def log_message(s, *a): pass
    def send_error(s, code, message=None, explain=None):
        if code == 404:
            body = (ROOT / "404.html").read_bytes()
            s.send_response(404); s.send_header("Content-Type", "text/html; charset=utf-8")
            s.send_header("Content-Length", str(len(body))); s.end_headers(); s.wfile.write(body)
        else: super().send_error(code, message, explain)
http.server.ThreadingHTTPServer(("127.0.0.1", int(sys.argv[1])), H).serve_forever()
