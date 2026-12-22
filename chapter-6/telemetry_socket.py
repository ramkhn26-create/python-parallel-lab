"""Chapter 6: TCP socket telemetry broadcaster & client (mirrors Chapter06/socket layout)."""
import json
import socket
import threading
import time


def start_server(host: str, port: int, ready_event: threading.Event) -> None:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as srv:
        srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        srv.bind((host, port))
        srv.listen(1)
        srv.settimeout(2.0)
        ready_event.set()
        try:
            conn, addr = srv.accept()
        except TimeoutError:
            return
        with conn:
            data = conn.recv(1024).decode("utf-8")
            print(f"[CH6-SERVER] From {addr}: {data}")
            ack = json.dumps({"ack": True, "received_bytes": len(data)})
            conn.sendall(ack.encode("utf-8"))


def run_client(host: str, port: int) -> None:
    time.sleep(0.1)
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as cli:
        cli.connect((host, port))
        event = {"camera": "karachi-shahrah-01", "plate": "KHI-4821", "confidence": 0.94}
        cli.sendall(json.dumps(event).encode("utf-8"))
        response = cli.recv(1024).decode("utf-8")
        print(f"[CH6-CLIENT] Server reply: {response}")


def run_demo() -> None:
    host, port = "127.0.0.1", 50555
    ready = threading.Event()
    server_thread = threading.Thread(target=start_server, args=(host, port, ready), daemon=True)
    server_thread.start()
    ready.wait(timeout=2.0)
    run_client(host, port)
    server_thread.join(timeout=2.0)


if __name__ == "__main__":
    run_demo()
