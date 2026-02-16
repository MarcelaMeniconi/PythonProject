import logging
from func_log import *

class Subject:

    observadores = []

    def agregar(self, obj):
        self.observadores.append(obj)

    def quitar(self, obj):
        pass

    def notificar(self, *args):
        for observador in self.observadores:
            observador.update(args)


class Observador:
    def update(self):
        raise NotImplementedError("Delegación de actualización")
    

class ObservadorIng(Observador):
    def __init__(self, obj):
        self.observado_a = obj
        self.observado_a.agregar(self)
        
        # Registro de Log del Observador, guarda el nombre del juego ingresado
        self.logger = create_logger('observador_logger', 'registro_observador.txt')

    def update(self, *args):
        print("Aquí están los parámetros: ", args)
        for i in args:
            self.logger.info(f"Juego ingresado: %s" % (i))
