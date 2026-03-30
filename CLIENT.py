import socket

HOST = '127.0.0.1'
PORT = 12345

s = socket.socket()
s.connect((HOST, PORT))

user = input("Username: ")
pwd = input("Password: ")

s.send(f"{user},{pwd}".encode())

res = s.recv(1024).decode()

if res.isdigit():
    print("OTP:", res)
    otp = input("Enter OTP: ")
    s.send(otp.encode())

    print(s.recv(1024).decode())
else:
    print(res)