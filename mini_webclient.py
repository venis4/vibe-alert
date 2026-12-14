import socket
import sys


def main():
    # newline="": 응답의 줄 끝(CRLF)을 바꾸지 않고 그대로 출력한다.
    sys.stdout.reconfigure(encoding="utf-8", newline="")
    request = "GET / HTTP/1.1\r\nHost: cafe.naver.com\r\nConnection: close\r\n\r\n"

    with socket.create_connection(("cafe.naver.com", 80), timeout=10) as sock:
        sock.sendall(request.encode("ascii"))
        response = b""
        while data := sock.recv(4096):  # 서버가 연결을 닫으면 끝난다.
            response += data

    print(response.decode("utf-8", errors="replace"))


if __name__ == "__main__":
    main()
