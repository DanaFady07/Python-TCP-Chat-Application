# Python TCP Chat Application

A real-time multi-client chat application built with Python using a Client-Server architecture.

## Technologies Used
- **Language:** Python 3
- **Libraries:** `socket`, `threading`
- **Architecture:** Client-Server over TCP Protocol

## Project Structure
- `server.py`: Initializes the TCP server, accepts multiple client connections concurrently, and broadcasts messages in real time.
- `client.py`: Connects to the server with a unique username to send and receive messages.
