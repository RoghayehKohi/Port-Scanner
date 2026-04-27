
import socket
import threading
import json

target = input("Please enter your IP address: ")
results = []
dataLock = threading.Lock()

def portScanner(port):
    theSocket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    theSocket.settimeout(2)
    result = theSocket.connect_ex((target, port))

    if result == 0:
        finalInfo = "Unknown"
        try:
            if port in [80, 8080, 443, 8000]:
                theSocket.send(b"HEAD / HTTP/1.1\r\nHost: localhost\r\n\r\n")

            thebanner = theSocket.recv(1024).decode().strip()
            finalInfo = thebanner

            if '\n' in thebanner:
                for line in thebanner.splitlines():
                    if "Server:" in line:
                        finalInfo = line.replace("Server:", "").strip()
                        break
                else:
                    finalInfo = thebanner.splitlines()[0]
        except:
            pass
        
        with dataLock:
            results.append({
                "Port": port,
                "Status": "Open",
                "Info": finalInfo
            })

        print(f"Port {port}: Open")

    else:
        pass
    
    theSocket.close()


threads = []

try:
    for ports in range(1, 1024):
        theThread = threading.Thread(target = portScanner, args = (ports, ))
        threads.append(theThread)
        theThread.start()

    for t in threads:
        t.join()

except KeyboardInterrupt:
    print("\nStopping scan. Saving results found so far!!!")

finally:
    with open("ScanResult.json", 'w') as w:
        json.dump(results, w, indent = 4)
















