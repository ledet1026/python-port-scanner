import socket
import threading
import time
try:
    target=input("enter Domain name or ip address of server: ")
    SERVER=socket.gethostbyname(target)
    print("Scanning server "+SERVER)
    
    def portscanner(port):
        scanner=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
        try:
            scanner.connect((SERVER,port))
            scanner.settimeout(0.5)
            print(f"port {port} is open")
        except socket.error:
            print(f"port {port} is closed")
        finally:
            scanner.close()
    choice=input("Do you want to scan common ports[Y/N]").lower()
    if choice=="y":
        common_port=[21,22,23,25,53,80,110,443,445,3389]
        print("common ports are 21,22,23,25,53,80,110,443,445,3389 ")
    else:
        starting_port=int(input("enter the start port number: "))
        ending_port=int(input("enter the end port number: "))
        if starting_port<0 or ending_port>65535:
            print("Error port number is must be in  range between 0-65535")
        elif starting_port > ending_port:
            print("starting port must be less that end port")
        elif ending_port-starting_port > 1000:
            print("Too many ports: please enter 1000 ranges ")
        else:
            print(f"Scanning port from {starting_port} to {ending_port}")
        common_port=list(range(starting_port,ending_port))
    thread_list=[]
    for x in common_port:
        thread=threading.Thread(target=portscanner,args=(x,))
        thread.daemon=True
        thread.start()
        thread_list.append(thread)
    for newth in thread_list:
        newth.join()
except socket.gaierror:
    print("the website name or ip address is unknow")
except Exception as e:
    print("unexpected error.....")



