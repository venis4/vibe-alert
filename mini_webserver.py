import sys
from http.server import BaseHTTPRequestHandler, HTTPServer

HOST = "127.0.0.1"
PORT = 8000
MESSAGE = "안녕하세요! 미니 웹서버입니다."


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        body = MESSAGE.encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    server = HTTPServer((HOST, PORT), Handler)
    print(f"http://{HOST}:{PORT} 에서 대기 중입니다. 종료하려면 Ctrl+C를 누르세요.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n서버를 종료합니다.")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
