import socket
import threading

HOST = "127.0.0.1"
PORT = 5555

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen()

clients = []
usernames = []

print(f"Server started on {HOST}:{PORT}")


def broadcast(message):
    for client in clients:
        try:
            client.send(message.encode())
        except:
            pass

def handle_client(client):
    while True:
        try:
            message = client.recv(1024).decode()

            if not message:
                break

            print(message)
            broadcast(message)

        except:
            break

    if client in clients:
        index = clients.index(client)
        username = usernames[index]

        clients.remove(client)
        usernames.remove(username)

        print(f"{username} left the chat.")
        broadcast(f"{username} left the chat.")

    client.close()



while True:
    client, address = server.accept()

    print(f"{address} connected.")

    client.send("USERNAME".encode())

    username = client.recv(1024).decode()

    clients.append(client)
    usernames.append(username)

    print(f"{username} joined the chat.")
    broadcast(f"{username} joined the chat.")

    thread = threading.Thread(target=handle_client, args=(client,))
    thread.start()