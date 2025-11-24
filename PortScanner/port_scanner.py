import socket
from threading import Thread

with open("targets.txt") as f:
    targets = [line.strip() for line in f.readlines()]

ports = [21, 22, 23, 25, 53, 80, 443, 3306]

def scan(target):
    print(f"\nScanning {target}...")
    for port in ports:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(0.5)
        try:
            s.connect((target, port))
            print(f"[+] {target}:{port} is open")
        except:
            pass
        finally:
            s.close()

threads = []
for target in targets:
    t = Thread(target=scan, args=(target,))
    t.start()
    threads.append(t)

for t in threads:
    t.join()
