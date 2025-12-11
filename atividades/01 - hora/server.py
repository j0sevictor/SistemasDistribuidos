import socket
from datetime import datetime

HOST = '127.0.0.1'
PORT = 65432

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.bind((HOST, PORT))
    s.listen()
    print("Servidor esperando conexões...")
    
    while True:
        conn, addr = s.accept()
        print('-+-'*15)
        print(f'Conexão estabelecida com {addr}')
        
        with conn:
            while True:
                data_rcv = conn.recv(1024)
                if not data_rcv: break
                print(f'Mensagem recebida: {data_rcv.decode()}')
                
                now_time = datetime.now().strftime('%H:%M:%S')
                conn.sendall(now_time.encode())
        print('Conexão encerrada...')
        
