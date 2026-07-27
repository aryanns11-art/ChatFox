import socket
import threading

HOST = "127.0.0.1"
PORT = 5555

username = input("Enter username: ")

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

            client.send(f"{username}: {message}".encode())

        except:
            break


receive_thread = threading.Thread(target=receive)
write_thread = threading.Thread(target=write)

receive_thread.start()
write_thread.start()