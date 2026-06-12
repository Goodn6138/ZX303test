import socket
import os
import binascii

PORT = int(os.environ.get("PORT", 4303))

sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
sock.bind(("0.0.0.0", PORT))
sock.listen(5)

print("Listening on", PORT)

while True:
    conn, addr = sock.accept()
    print("Connected:", addr)

    while True:
        data = conn.recv(4096)
        if not data:
            break
        print("HEX:", binascii.hexlify(data).decode())
        print("RAW:", data)

    conn.close()
