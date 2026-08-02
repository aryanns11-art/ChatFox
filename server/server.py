import socket
import threading

HOST = "127.0.0.1"
PORT = 5555

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen()

clients = {}

print(f"Server started on {HOST}:{PORT}")

def handle_command(sender, message):
    parts = message.split(" ", 2)

    command = parts[0].lower()

    if command == "/msg":

        if len(parts) < 3:
            clients[sender].send("Usage: /msg <username> <message>".encode())
            return

        receiver = parts[1]
        private_message = parts[2]

        send_private_message(sender, receiver, private_message)

    elif command == "/online":

        online_users = ", ".join(clients.keys())

        clients[sender].send(f"Online Users: {online_users}".encode())

    elif command == "/help":

        help_text = ("\nAvailable Commands:\n""/msg <user> <message> - Send private message\n""/online - Show online users\n""/help - Show commands\n")

        clients[sender].send(help_text.encode())

    else:
        clients[sender].send("Unknown command. Type /help".encode())


def send_private_message(sender, receiver, message):

    if receiver in clients:

        clients[receiver].send(f"[Private] {sender}: {message}".encode())
        clients[sender].send(f"[You -> {receiver}] {message}".encode())

    else:
        clients[sender].send(f"User '{receiver}' is not online.".encode())

def broadcast(message):
    for client in clients.values():
        try:
            client.send(message.encode())
        except:
            pass


def get_username(client):
    for username, sock in clients.items():
        if sock == client:
            return username
    return None


def handle_client(client):

    while True:
        try:
            message = client.recv(1024).decode()
            sender = get_username(client)

            if not message:
                break

            if message.startswith("/"):
                handle_command(sender, message)
            else:
                broadcast(f"{sender}: {message}")

            print(f"{sender}: {message}")

        except:
            break

    username = get_username(client)

    if username:
        del clients[username]
        print(f"{username} left the chat.")
        broadcast(f"{username} left the chat.")

    client.close()



while True:
    client, address = server.accept()

    print(f"{address} connected.")

    client.send("USERNAME".encode())

    username = client.recv(1024).decode()

    clients[username] = client

    print(f"{username} joined the chat.")
    broadcast(f"{username} joined the chat.")

    thread = threading.Thread(target=handle_client, args=(client,))
    thread.start()