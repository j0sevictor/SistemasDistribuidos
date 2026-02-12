import rpyc
from rpyc.utils.server import ThreadedServer
from datetime import datetime

class ServerServices(rpyc.Service):
    
    def on_connect(self, conn):
        print('O cliente foi conectado')
        
    def on_disconnect(self, conn):
        print('O cliente foi desconectado')
    
    def exposed_get_time(self) -> str:
        return str(datetime.now())
    
    def exposed_revert(self, text: str) -> str:
        return text[::-1]
    
if __name__ == '__main__':
    t = ThreadedServer(ServerServices, port=65432)
    print('Server está on')
    t.start()
