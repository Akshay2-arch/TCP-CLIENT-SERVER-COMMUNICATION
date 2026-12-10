import socket
client_socket=socket.socket(socket.AF_INET, socket.SOCK_STREAM) 
client_socket.connect(('127.0.0.1',12345))
payload= 'hey server'

try:
    while True:
        client_socket.send(payload.encode('utf-8'))
        data=client_socket.recv(1024)
        print("Message from server:", data.decode('utf-8'))
        more=input("Do you want to send more data? (y/n): ")
        if more.lower()=='y':
            payload=input("Enter the data to send: ")
        else:
            break
except ConnectionError:
    print("connection lost with server.") 
client_socket.close()
        