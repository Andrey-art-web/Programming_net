import socket

HOST = '127.0.0.1'
PORT = 50432

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
    sock.connect((HOST, PORT))
    while True:
        try:
            data_to_send = input("Message to send: ").strip()
            if not data_to_send:
                print("Пустой ввод, попробуйте снова.")
                continue

            sock.sendall(data_to_send.encode())

            if data_to_send.lower() == "shutdown":
                print("Запрошено выключение сервера.")
                # Пытаемся отправить ещё одно сообщение после shutdown
                try:
                    sock.sendall(b"test after shutdown")
                    data = sock.recv(1024)
                    if data:
                        print("Received:", data.decode())
                    else:
                        print("Сервер отключился.")
                        print("Process finished with exit code 0")
                        break
                except ConnectionError:
                    print("Сервер отключился.")
                    print("Process finished with exit code 0")
                    break

            data_bytes_received = sock.recv(1024)
            if not data_bytes_received:
                print("Сервер отключился.")
                print("Process finished with exit code 0")
                break

            data_received = data_bytes_received.decode()
            print("Received:", data_received)

        except ConnectionError:
            print("Соединение разорвано.")
            print("Process finished with exit code 0")
            break