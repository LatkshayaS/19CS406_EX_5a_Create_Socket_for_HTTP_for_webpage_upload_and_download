
import socket

s = socket.socket()
s.connect(("localhost", 8081))

ch = input("1.Download 2.Upload: ")

if ch == "1":
    req = "GET / HTTP/1.1\r\nHost: localhost\r\n\r\n"
    s.send(req.encode())
    data = s.recv(4096)
    print(data.decode())

else:
    msg = input("Enter data to upload: ")
    req = "POST / HTTP/1.1\r\nHost: localhost\r\nContent-Length: " + str(len(msg.encode())) + "\r\n\r\n" + msg
    s.send(req.encode())
    data = s.recv(1024)
    print(data.decode())

s.close()
