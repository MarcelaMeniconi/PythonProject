from tkinter import ttk
import re
from peewee import *
from observador import Subject
from func_log import *


# Configuración de la base de datos SQLite
db = SqliteDatabase("biblioteca.db")

# Configuracion de ORM peewee
class BaseModel(Model):
    """
    Clase base modelo de la base de datos.
    
    Definida para interactuar con los modelos de Peewee.
    """
    class Meta:
        database = db
        
class Juegos(BaseModel):
    """
    Representa a la tabla 'Juegos' en la base de datos SQLite.
    
    Atributos: Columnas que contendra la tabla
    
        * :id (int): Identificador único del juego.
        
        * :nombre (str): Nombre del juego.
        
        * :edad (str): Edad recomendada para el juego.
        
        * :cant (str): Cantidad de juegos disponibles.
        
        * :duracion (str): Duración del juego en minutos.
    """ 
    id = AutoField(unique=True)
    nombre = CharField()
    edad = CharField()
    cant = CharField()
    duracion = CharField()
    
# Conecta a la base de datos y crear la tabla
db.connect()
db.create_tables([Juegos])

#Crea la variable y el archivo donde se guarga el log
logger_decorador = create_logger('decorador_logger', 'registro_decorador.txt')

   
class Crud(Subject):
    """
    Clase para realizar operaciones CRUD en la base de datos.
    
    Atributos:
    
        * :nombre (tk.StringVar): Variable asociada al nombre del juego.
        
        * :edad (tk.StringVar): Variable asociada a la edad recomendada del juego.
        
        * :cant (tk.StringVar): Variable asociada a la cantidad de juegos disponibles.
        
        * :duracion (tk.StringVar): Variable asociada a la duración del juego en minutos.
        
        * :tree (ttk.Treeview): Widget de Tkinter para mostrar los datos de los juegos.
    """
    
    def __init__(self,nombre, edad, cant, duracion,tree):
        """
        Constructor de la clase Crud.
        
        Argumento instanciables:
        
            *:nombre: Variable asociada al nombre del juego.
        
            *:edad: Variable asociada a la edad recomendada del juego.
        
            *:cant: Variable asociada a la cantidad de juegos disponibles.
        
            *:duracion: Variable asociada a la duración del juego en minutos.
        
            *:tree: Widget de Tkinter para mostrar los datos de los juegos.
        """    
        self.nombre = nombre
        self.edad = edad
        self.cant = cant
        self.duracion = duracion
        self.tree = tree
    
    # Metodo del Decorador
    def msj_consola(funcion):
        def envoltura(*args, **kwargs):
            nota = "Se ejecuto la funcion: %s" % funcion.__name__
            print("Se ejecuto : %s " % funcion.__name__)
            
            # Registro de log del Decorador, guarda el nombre del metodo que fue usado.
            logger_decorador.info(nota)
            return funcion(*args, **kwargs)
        return envoltura      
        
    @msj_consola   
    def ingreso(self): 
        """
        Agrega un nuevo juego a la base de datos, si el nombre es válido según el regex,
        el cual permite solo caracteres alfanuméricos y espacios.
        
        :returns: Mensajes que indican si un ingreso fue exitoso o si hubo un error.
        """
        juegos = Juegos() # Generacion de instancia para la clase Juegos
        
        patron = "^(?!\s*$)[a-záéíóúA-Z0-9\s]+$"  # Regex de validacion de campo alfanumerico
        patron2 = "^(?!\s*$)[0-9\s]+$"  # Regex de validacion de campo numerico
        cadena = self.nombre.get()
        c2 = self.edad.get()
        c3 = self.cant.get()
        c4 = self.duracion.get()
        
        if (re.match(patron, cadena)):
            # Validacion campo nombre
            juegos.nombre = self.nombre.get()
            if (re.match(patron2, c2)):
                # Validacion campo edad
                juegos.edad = self.edad.get()
                if (re.match(patron2, c3)):
                    # Validacion campo cantidad
                    juegos.cant = self.cant.get()
                    if (re.match(patron2, c4)):
                        # Validacion campo duracion
                        juegos.duracion = self.duracion.get()
                        juegos.save()
            
                        self.refreshtree()  # Actualiza el treeview
                        
                        # Metodo del observador que registra el nombre del juego ingresado
                        self.notificar(self.nombre.get())
                        
                        # Restablece ese valor a los campos
                        self.nombre.set("-")
                        self.edad.set("-")
                        self.cant.set("-")
                        self.duracion.set("-")
                        
                        return "Ingreso Exitoso"
                    else:
                        return "Error, ingrese valores numericos en duracion"
                else:
                    return "Error, ingrese valores numericos en cantidad"
            else:
                return "Error, ingrese valores numericos en edad"
        else:
            return "Error, valor invalido en nombre"
        
        
    def refreshtree(self):
        """
        Actualiza el Treeview con los datos más recientes de la base de datos.
        """
        records = self.tree.get_children()
        for element in records:
            self.tree.delete(element)
        for fila in Juegos.select():
            self.tree.insert("", 0, text=fila.id, values=(fila.nombre, fila.edad, fila.cant, fila.duracion))
    
    @msj_consola
    def modificar(self,):
        """
        Modifica los datos de un juego ya existente en la base de datos según el ID seleccionado en el Treeview.
        
        Actualiza el nombre, edad, cantidad y duración del juego.
        
        :returns: Mensaje indicando si la modificación fue exitosa.
        """
        selected = self.tree.item(self.tree.focus())  # Obtiene el ítem seleccionado en el Treeview
        valor = selected["text"]
        
        nombre = self.nombre.get()
        edad = self.edad.get()
        cant = self.cant.get()
        duracion = self.duracion.get()
        
        juegos = Juegos() # Generacion de instancia para la clase Juegos
        
        patron = "^(?!\s*$)[a-záéíóúA-Z0-9\s]+$"  # Regex de validacion de campo alfanumerico
        patron2 = "^(?!\s*$)[0-9\s]+$"  # Regex de validacion de campo numerico
       
        if (re.match(patron, nombre)):
            # Validacion campo nombre
            juegos.nombre = self.nombre.get()
            if (re.match(patron2, edad)):
                # Validacion campo edad
                juegos.edad = self.edad.get()
                if (re.match(patron2, cant)):
                    # Validacion campo cantidad
                    juegos.cant = self.cant.get()
                    if (re.match(patron2, duracion)):
                        # Validacion campo duracion
                        juegos.duracion = self.duracion.get()          
                        actualizar = Juegos.update(nombre=self.nombre.get(), edad=self.edad.get(), cant=self.cant.get(), duracion=self.duracion.get()).where(Juegos.id == valor)
                        
                        actualizar.execute()  # Actualiza los valores en la base de datos
                        self.refreshtree()  # Actualiza la vista del tree
                        
                        # Restablece ese valor a los campos
                        self.nombre.set("-")
                        self.edad.set("-")
                        self.cant.set("-")
                        self.duracion.set("-")
                        return "Modificacion Exitosa"
                    else:
                        return "Error, ingrese valores numericos en duracion"
                else:
                    return "Error, ingrese valores numericos en cantidad"
            else:
                return "Error, ingrese valores numericos en edad"
        else:
            return "Error, valor invalido en nombre"
    
    @msj_consola   
    def eliminar(self):
        """
        Elimina un juego de la base de datos utilizando la seleccion en el treeview.
        
        :returns: Mensaje indicando si la eliminacion exitosa.
        """    
        selected = self.tree.item(self.tree.focus())
        valor = selected["text"]
        
        borrar = Juegos.get(Juegos.id == valor)
        borrar.delete_instance()
            
        self.refreshtree()  # Actualiza la vista del tree
        
        # Restablece ese valor al campo
        self.nombre.set("-")
        self.edad.set("-")
        self.cant.set("-")
        self.duracion.set("-")
        return "Se elimino el Registro"
        
     
    @msj_consola      
    def buscar(self):
        """
        Busca juegos en la base de datos que contengan el texto del nombre proporcionado y devuelve los juegos que coincidan.
        
        :returns: Los registros encontrados que coinciden con el nombre.
        """ 
        nombre = self.nombre.get()
        
        # Condicional que verifica que el campo contenga un valor de busqueda valido.
        # Es decir, que el campo no este vacio o contenga el caracter que se setea luego de una accion.
        if nombre in ("", "-"):
            return "No"
        else:
            seleccion = (Juegos.select(Juegos)).where(Juegos.nombre.contains(self.nombre.get()))  # Permite la busqueda de un nombre incompleto
            return seleccion.execute()