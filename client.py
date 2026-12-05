import socket
import threading

HOST = "127.0.0.1"
PORT = 5555


def receive_messages(client_socket):
    while True:
        try:
            message = client_socket.recv(1024)

            if not message:
                print("\nConnection with server was closed.")
                break

            decoded_message = message.decode("utf-8")

            print(f"\n{decoded_message}")
            print("You: ", end="", flush=True)

        except ConnectionResetError:
            print("\nServer connection was lost.")
            break

        except OSError:
            break

        except Exception as error:
            print(f"\nReceiving error: {error}")
            break


def start_client():
    client_socket = socket.socket(
        socket.AF_INET,
        socket.SOCK_STREAM
    )

    try:
        client_socket.connect((HOST, PORT))

        print("=" * 45)
        print("Connected to TCP Chat Server")
        print("Enter /quit to leave the chat")
        print("=" * 45)

        while True:
            server_message = (
                client_socket.recv(1024)
                .decode("utf-8")
            )

            if server_message == "USERNAME":

                username = input(
                    "Enter your username: "
                ).strip()

                client_socket.send(
                    username.encode("utf-8")
                )

            elif server_message == "USERNAME_TAKEN":

                print(
                    "Username is empty or already used."
                )

                username = input(
                    "Enter another username: "
                ).strip()

                client_socket.send(
                    username.encode("utf-8")
                )

            elif server_message == "USERNAME_ACCEPTED":

                print(
                    "Username accepted. "
                    "You can start chatting."
                )

                break

        receive_thread = threading.Thread(
            target=receive_messages,
            args=(client_socket,),
            daemon=True
        )

        receive_thread.start()

        while True:
            message = input("You: ")

            if not message.strip():
                continue

            client_socket.send(
                message.encode("utf-8")
            )

            if message.strip().lower() == "/quit":
                break

    except ConnectionRefusedError:
        print("Could not connect to the server.")
        print("Make sure server.py is running first.")

    except Exception as error:
        print(f"Client error: {error}")

    finally:
        try:
            client_socket.close()
        except:
            pass

        print("Client program closed.")


if __name__ == "__main__":
    start_client()