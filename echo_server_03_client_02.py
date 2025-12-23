import socket
import sys

HOST = '127.0.0.1'
PORT = 50431

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
    sock.connect((HOST, PORT))
    print(f'Подключено к {HOST}:{PORT}')

    while True:
        try:
            data_to_send = input("Message to send: ")
        except EOFError:
            print("\nВвод завершен")
            break

        if data_to_send.strip() == '':
            continue  # игнорируем пустой ввод

        data_bytes_send = data_to_send.encode()
        sock.sendall(data_bytes_send)

        if data_to_send.lower() in ('quit', 'exit', 'shutdown'):
            print("Запрос на отключение отправлен")
            break

        try:
            data_bytes_received = sock.recv(1024)
        except ConnectionError:
            print("Сервер разорвал соединение")
            print("Process finished with exit code 0")
            sys.exit(0)

        if not data_bytes_received:
            print("Сервер закрыл соединение")
            print("Process finished with exit code 0")
            break

        data_received = data_bytes_received.decode()
        print("Received:", data_received)

print("Process finished with exit code 0")