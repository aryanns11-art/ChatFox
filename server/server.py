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
            clients[sender].sendall("Usage: /msg <username> <message>\n".encode())
            return

        receiver = parts[1]
        private_message = parts[2]

        send_private_message(sender, receiver, private_message)

    elif command == "/online":

        online_users = ", ".join(clients.keys())
        clients[sender].sendall(f"Online Users: {online_users}\n".encode())

    elif command == "/help":

        help_text = ("\nAvailable Commands:\n"
                     "/msg <user> <message> - Send private message\n"
                     "/online - Show online users\n"
                     "/help - Show commands\n")

        clients[sender].sendall(f"{help_text}\n".encode())

    else:

        clients[sender].sendall("Unknown command. Type /help\n".encode())


def send_private_message(sender, receiver, message):

    if receiver in clients:

        clients[receiver].sendall(f"[Private] {sender}: {message}\n".encode())
        clients[sender].sendall(f"[You -> {receiver}] {message}\n".encode())

    else:

        clients[sender].sendall(f"User '{receiver}' is not online.\n".encode())


def broadcast(message):

    for client in clients.values():

        try:
            client.sendall(f"{message}\n".encode())

        except:
            pass


def get_username(client):

    for username, sock in clients.items():

        if sock == client:
            return username

    return None


def send_user_list():

    user_list = ", ".join(clients.keys())

    for client in clients.values():

        try:
            client.sendall(f"USERLIST:{user_list}\n".encode())

        except:
            pass


def handle_client(client):

    while True:

        try:

            message = client.recv(1024).decode()

            if not message:
                break

            message = message.strip()

            sender = get_username(client)

            if message.startswith("/"):
                handle_command(sender, message)

            else:
                broadcast(f"{sender}: {message}")

            print(f"{sender}: {message}")

        except Exception as error:

            print(f"Client error: {error}")
            break

    username = get_username(client)

    if username:

        del clients[username]

        print(f"{username} left the chat.")

        broadcast(f"{username} left the chat.")

        send_user_list()

    client.close()


while True:

    client, address = server.accept()

    print(f"{address} connected.")

    client.sendall("USERNAME\n".encode())

    username = client.recv(1024).decode().strip()

    clients[username] = client

    print(f"{username} joined the chat.")

    thread = threading.Thread(target=handle_client, args=(client,), daemon=True)
    thread.start()

    broadcast(f"{username} joined the chat.")

    send_user_list()