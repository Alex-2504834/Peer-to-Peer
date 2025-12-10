import socket


host = "127.0.0.1"
port = 65432

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as socket:
    socket.bind((host, port))
    socket.listen()
    connection, adress = socket.accept()
    with connection:
        print(f"Connected by {adress}")
        while True:
            data = connection.recv(1024)
            if not data:
                break
            connection.sendall(data)