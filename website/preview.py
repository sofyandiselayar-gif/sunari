"""Pratinjau lokal yang meniru Cloudflare Pages: /kamar menyajikan kamar.html, alamat yang
tidak ada menyajikan 404.html.  Jalankan dari folder website/:  python3 preview.py  lalu buka
http://localhost:8000"""
import http.server, os, sys

os.chdir(os.path.dirname(os.path.abspath(__file__)))
PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8000


class Handler(http.server.SimpleHTTPRequestHandler):
    def send_head(self):
        path = self.path.split("?")[0].split("#")[0]
        if path != "/" and not os.path.splitext(path)[1] and os.path.exists(path.lstrip("/") + ".html"):
            self.path = path + ".html"
        return super().send_head()

    def send_error(self, code, message=None, explain=None):
        if code == 404 and os.path.exists("404.html"):
            body = open("404.html", "rb").read()
            self.send_response(404)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        else:
            super().send_error(code, message, explain)


print(f"Pratinjau: http://localhost:{PORT}")
http.server.ThreadingHTTPServer(("", PORT), Handler).serve_forever()
