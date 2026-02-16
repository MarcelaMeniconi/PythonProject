from tkinter import Tk
from vista import Ventana
import observador

class Controller:
    """
    Está es la clase Controlador
    """
    def __init__(self, root):
        self.root_controler = root
        self.objeto_vista = Ventana(self.root_controler)
        self.observador = observador.ObservadorIng(self.objeto_vista.objeto_base)


if __name__ == "__main__":
    """
    Main de la aplicacion en el Controlador
    """
    window = Tk()
    app = Controller(window)
    app.objeto_vista.vista_refreshtree()
    window.mainloop()
    
