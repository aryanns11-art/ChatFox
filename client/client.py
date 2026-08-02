import socket
import threading
from auth import register, login

HOST = "127.0.0.1"
PORT = 5555

while True:

    print("\n=====ChatFox=====")
    print("1. Register")
    print("2. Login")
    print("3. Exit")

    choice = input("Choose: ")

    if choice == "1":

        username = input("Username: ")
        password = input("Password: ")

        register(username, password)

    elif choice == "2":

        username = input("Username: ")
        password = input("Password: ")

        if login(username, password):
            break

    elif choice == "3":
        exit()

    else:
        print("Invalid choice.")

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))


def receive():
    while True:
        try:
            message = client.recv(1024).decode()

            if message == "USERNAME":
                client.send(username.encode())
            else:
                print(message)

        except:
            print("Disconnected from server.")
            client.close()
            break


def write():
    while True:
        try:
            message = input()

            if message.lower() == "/quit":
                client.close()
                break

            if message.startswith("/"):
                client.send(message.encode())
            else:
                client.send(f"{username}: {message}".encode())

        except:
            break


receive_thread = threading.Thread(target=receive)
write_thread = threading.Thread(target=write)

receive_thread.start()
write_thread.start()