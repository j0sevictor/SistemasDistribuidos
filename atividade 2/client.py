import rpyc

ADDRESS = 'localhost'
PORT = 65432

conn = rpyc.connect(ADDRESS, PORT)

server_time = conn.root.get_time()

print(f'O servidor disse que são: {server_time}')

text = 'Esta frase é um Palindromo!!!'
print(f'A frase original:\n{text}\nAfrase retornada:\n{conn.root.revert(text)}')

conn.close()