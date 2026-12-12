
import socket

target = "127.0.0.1"
print("Scanning apna khud ka mobile...")

for port in [21, 22, 80, 443, 8080]:
    s = socket.socket()
    s.settimeout(1)
    result = s.connect_ex((target, port))
    if result == 0:
        print(f"Port {port} - KHULA HAI")
    else:
        print(f"Port {port} - BAND HAI")
    s.close()

print("Scan khatam!")

