import socket
import threading

HOST = "0.0.0.0"
PORT = 5000

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen()

clients = []
names = []

print("Server started...")

# broadcast to all clients
def broadcast(message, sender_conn=None):
    for client in clients:
        if client != sender_conn:
            try:
                client.send(message)
            except:
                client.close()
                if client in clients:
                    clients.remove(client)

# handle each client
def handle_client(conn):
    while True:
        try:
            message = conn.recv(1024)
            if not message:
                break
            broadcast(message, conn)
        except:
            break

    index = clients.index(conn)
    name = names[index]
    print(f"{name} disconnected")

    clients.remove(conn)
    names.remove(name)
    conn.close()
    broadcast(f"{name} left the chat".encode())

# accept new clients
def receive():
    while True:
        conn, addr = server.accept()
        print(f"Connected with {addr}")

        conn.send("NAME".encode())
        name = conn.recv(1024).decode()

        names.append(name)
        clients.append(conn)

        print(f"{name} joined!")

        broadcast(f"{name} joined the chat!".encode())
        conn.send("Connected to server!".encode())

        thread = threading.Thread(target=handle_client, args=(conn,))
        thread.start()

receive()