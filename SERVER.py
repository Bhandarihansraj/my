import socket, random

HOST = '127.0.0.1'
PORT = 12345

USERNAME = "admin"
PASSWORD = "1234"

s = socket.socket()
s.bind((HOST, PORT))
s.listen(1)

print("Server Started")

conn, addr = s.accept()

data = conn.recv(1024).decode()
user, pwd = data.split(",")

if user == USERNAME and pwd == PASSWORD:
    otp = str(random.randint(1000, 9999))
    print("OTP:", otp)
    conn.send(otp.encode())

    entered = conn.recv(1024).decode()

    if entered == otp:
        conn.send("Access Granted".encode())
    else:
        conn.send("Wrong OTP".encode())
else:
    conn.send("Invalid Login".encode())