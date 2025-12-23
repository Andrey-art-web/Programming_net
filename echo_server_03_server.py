import socket
import threading
import sys

HOST = '127.0.0.1'
PORT = 50431

clients = []
shutdown_flag = threading.Event()


def handle_connection(sock, addr):
    with sock:
        print("Подключение по", addr)
        clients.append(sock)

        while not shutdown_flag.is_set():
            try:
                data = sock.recv(1024)
            except ConnectionError:
                print(f'Клиент {addr} внезапно отключился в процессе отправки данных на сервер')
                break

            if not data:
                print(f'Клиент {addr} отключился (пустые данные)')
                break

            message = data.decode().strip()
            print(f'Received: {message}, from {addr}')

            if message.lower() in ('quit', 'exit'):
                print(f'Клиент {addr} запросил отключение')
                break

            if message.lower() == 'shutdown':
                print(f'Клиент {addr} запросил выключение сервера')
                shutdown_flag.set()
                break

            if message == '':
                continue  # игнорируем пустые сообщения

            data = message.upper().encode()
            print(f'Send: {data.decode()}, to {addr}')
            try:
                sock.sendall(data)
            except ConnectionError:
                print(f'Клиент {addr} внезапно отключился, не могу отправить данные')
                break

        clients.remove(sock) if sock in clients else None
        print("Отключение по", addr)


if __name__ == '__main__':
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as serv_sock:
        serv_sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        serv_sock.bind((HOST, PORT))
        serv_sock.listen()
        print(f'Сервер запущен на {HOST}:{PORT}')

        while not shutdown_flag.is_set():
            print('Ожидаю соединения...')
            try:
                serv_sock.settimeout(1)
                my_sock, my_addr = serv_sock.accept()
            except socket.timeout:
                continue
            except KeyboardInterrupt:
                print('Сервер остановлен вручную')
                break

            print(f'Подключен клиент: {my_addr}')
            thread = threading.Thread(target=handle_connection, args=(my_sock, my_addr))
            thread.daemon = True
            thread.start()

        print('Выключение сервера...')
        for client in clients:
            client.close()
        sys.exit(0)