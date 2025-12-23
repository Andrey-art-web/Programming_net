import socket

HOST = '127.0.0.1'
PORT = 50432

def handle_client(sock, addr):
    with sock:
        print(f"Подключение по {addr}")
        while True:
            try:
                data = sock.recv(1024)
                if not data:
                    print(f"Клиент {addr} отключился.")
                    break
                msg = data.decode().strip()
                print(f"Received: {msg}, from {addr}")

                if msg.lower() == "exit":
                    print(f"Клиент {addr} запросил отключение.")
                    sock.sendall(b"Disconnecting...")
                    break
                elif msg.lower() == "shutdown":
                    print(f"Клиент {addr} запросил выключение сервера.")
                    sock.sendall(b"Shutting down server...")
                    return "shutdown"
                else:
                    response = msg.upper()
                    sock.sendall(response.encode())
            except ConnectionError as e:
                print(f"Клиент {addr} отключился с ошибкой: {e}")
                break
        print(f"Отключение по {addr}")

if __name__ == '__main__':
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as serv_sock:
        serv_sock.bind((HOST, PORT))
        serv_sock.listen()
        print(f"Сервер запущен на {HOST}:{PORT}")
        while True:
            print('Ожидаю подключения...')
            sock, addr = serv_sock.accept()
            result = handle_client(sock, addr)
            if result == "shutdown":
                print("Сервер выключается по команде клиента.")
                break