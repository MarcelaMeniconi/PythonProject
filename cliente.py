import socket
import sys

HOST, PORT = "localhost", 9999
data = " ".join(sys.argv[1:])
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

# Mensaje que envia el Cliente al Servidor.
mensaje = "Gloomhaven"
mensaje2 = "Nombre que no esta"

sock.sendto(mensaje.encode("UTF-8"), (HOST, PORT))
sock.sendto(mensaje2.encode("UTF-8"), (HOST, PORT))

# Respuesta que recibe del Servidor.
respuesta, _ = sock.recvfrom(1024)
respuesta2, _ = sock.recvfrom(1024)

# Se imprime la respuesta al Cliente en su consola.
print(f"Respuesta del servidor: {respuesta.decode()}")
print(f"Respuesta del servidor: {respuesta2.decode()}")

sock.close()
