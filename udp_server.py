import socketserver
from pathlib import Path
from func_log import *
import sqlite3

global PORT

class MyUDPHandler(socketserver.BaseRequestHandler):
    def handle(self):
        
        data = self.request[0].strip().decode()
        socket = self.request[1]
        
        # Registro de log del Servidor
        logger_server = create_logger('server_logger', 'registro_server.txt')
        
        # Interaccion con la base de datos para buscar lo que pide Cliente       
        conn = sqlite3.connect('biblioteca.db')
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM Juegos WHERE nombre = ?", (data,))
        resultado = cursor.fetchone()
        
        # Registro de Log del Servidor, guarda los datos que devuelve la base de datos sobre la consulta del cliente
        logger_server.info(resultado)
        
        # Formato en el que se guarda la respuesta en el log
        if resultado:
            respuesta = f"Encontrado {resultado}"
        else: 
            respuesta = "No fue Encontrado"
            
        socket.sendto(respuesta.encode(), self.client_address)


if __name__ == "__main__":
    HOST, PORT = "localhost", 9999
    with socketserver.UDPServer((HOST, PORT), MyUDPHandler) as server:
        server.serve_forever()
