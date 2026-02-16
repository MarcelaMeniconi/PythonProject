import os
import sys
from pathlib import Path
import subprocess
import threading

theproc=""

class Servidor:
    
    def __init__(self,):
        
        self.raiz = Path(__file__).resolve().parent
        self.ruta_server = os.path.join(self.raiz,'udp_server.py')

    def try_connection(self, ):
        """
        Intenta realizar la conexion con el Servidor.
        """
        if theproc != "":
            theproc.kill()
            threading.Thread(target=self.lanzar_servidor, args=(True,), daemon=True).start()
        else:
            threading.Thread(target=self.lanzar_servidor, args=(True,), daemon=True).start()
        
        print("Inicio de Servidor")
        
    def lanzar_servidor(self, var):
        """
        Realiza el lanzamiento del Servidor.
        """
        the_path = self.ruta_server
        if var==True:
            global theproc
            theproc = subprocess.Popen([sys.executable, the_path])
            theproc.communicate()
        else:
            print("")

    def stop_server(self, ):
        """
        Realiza el cierre del Servidor.
        """
        global theproc
        if theproc != "":
            theproc.kill()
            
        print("Servidor Cerrado") 

 