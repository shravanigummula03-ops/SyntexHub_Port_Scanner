import socket
from concurrent.futures import ThreadPoolExecutor

target = input("Enter host name: ")
ports = range(1, 1025)

def scan(port):
    try:
        s = socket.socket()
        s.settimeout(1)
        result = s.connect_ex((target, port))
        if result == 0:
            print(f"Port {port} is OPEN")
        s.close()
    except:
        pass

with ThreadPoolExecutor(max_workers=100) as executor:
    executor.map(scan, ports)