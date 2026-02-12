import socket

HOST = '10.0.211.87'
PORT = 65432

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.connect((HOST, PORT))
    print(f'Conectado com {HOST} na porta {PORT}')
    
    while True:
        message = input('Digite uma mensagem para o servidor: ')
        
        if message.lower() == 'sair': break
        if not message: message = ' '
        
        s.sendall(message.encode())
        data = s.recv(1024)
        print('\nO servidor respondeu:')
        print(f'"\n{data.decode()}\n"\n')        
