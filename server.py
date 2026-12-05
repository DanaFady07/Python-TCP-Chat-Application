import socket
import threading

HOST = "127.0.0.1"
PORT = 5555

clients = []
usernames = {}


def broadcast(message, sender_socket=None):
    disconnected_clients = []

    for client in clients:
        if client != sender_socket:
            try:
                client.send(message)
            except:
                disconnected_clients.append(client)

    for client in disconnected_clients:
        remove_client(client)


def remove_client(client_socket):
    if client_socket in clients:
        clients.remove(client_socket)

    username = usernames.pop(client_socket, "Unknown")

    try:
        client_socket.close()
    except:
        pass

    print(f"{username} disconnected.")

    leave_message = f"{username} left the chat.".encode("utf-8")
    broadcast(leave_message)


def handle_client(client_socket):
    username = usernames[client_socket]

    while True:
        try:
            message = client_socket.recv(1024)

            if not message:
                break

            decoded_message = message.decode("utf-8")

            if decoded_message.strip().lower() == "/quit":
                break

            full_message = f"{username}: {decoded_message}"

            print(full_message)

            broadcast(
                full_message.encode("utf-8"),
                sender_socket=client_socket
            )

        except ConnectionResetError:
            break

        except Exception as error:
            print(f"Error with {username}: {error}")
            break

    remove_client(client_socket)


def start_server():
    server_socket = socket.socket(
        socket.AF_INET,
        socket.SOCK_STREAM
    )

    server_socket.setsockopt(
        socket.SOL_SOCKET,
        socket.SO_REUSEADDR,
        1
    )

    try:
        server_socket.bind((HOST, PORT))
        server_socket.listen()

        print("=" * 45)
        print("TCP Chat Server is running")
        print(f"Server address: {HOST}")
        print(f"Server port: {PORT}")
        print("=" * 45)

        while True:
            client_socket, client_address = server_socket.accept()

            print(f"New connection from {client_address}")

            client_socket.send("USERNAME".encode("utf-8"))

            username = (
                client_socket.recv(1024)
                .decode("utf-8")
                .strip()
            )

            while not username or username in usernames.values():

                client_socket.send(
                    "USERNAME_TAKEN".encode("utf-8")
                )

                username = (
                    client_socket.recv(1024)
                    .decode("utf-8")
                    .strip()
                )

            clients.append(client_socket)
            usernames[client_socket] = username

            client_socket.send(
                "USERNAME_ACCEPTED".encode("utf-8")
            )

            print(f"{username} joined the chat.")

            join_message = (
                f"{username} joined the chat."
            ).encode("utf-8")

            broadcast(
                join_message,
                sender_socket=client_socket
            )

            client_thread = threading.Thread(
                target=handle_client,
                args=(client_socket,),
                daemon=True
            )

            client_thread.start()

            print(
                f"Active connections: "
                f"{threading.active_count() - 1}"
            )

    except OSError as error:
        print(f"Server error: {error}")
        print("The port may already be in use.")

    except KeyboardInterrupt:
        print("\nServer stopped by administrator.")

    finally:
        for client in clients:
            try:
                client.close()
            except:
                pass

        server_socket.close()


if __name__ == "__main__":
    start_server()