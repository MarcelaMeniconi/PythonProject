from tkinter import Tk, StringVar, IntVar, Label, Entry, ttk, Button
from tkinter.messagebox import *
from modelo import Crud
from metodos_servidor import Servidor

class Ventana():
    """
    Clase que define la interfaz gráfica del usuario para la aplicacion.
    
    Atributos:
        
        * root (Tk): Ventana principal de la interfaz gráfica.
        
        * titulo (Label): Etiqueta principal con el título de la aplicación.
        
        * var_nombre (StringVar): Variable para almacenar el nombre del juego.
        
        * var_edad (StringVar): Variable para almacenar la edad mínima recomendada del juego.
        
        * var_cant (StringVar): Variable para almacenar la cantidad máxima de jugadores del juego.
        
        * var_duracion (StringVar): Variable para almacenar la duración promedio de la partida en minutos.
        
        * tree (ttk.Treeview): Widget para mostrar los datos en formato tabla.
    """
    def __init__(self, window):
        """Constructor de la clase Ventana.
        
        Recibe el argumento: 
        
        window (Tk): Es el objeto de la ventana principal de la aplicación.
        """
        self.root = window
        self.root.title("Juegos de Mesa")
        self.root.configure(background="dark gray")
               
        # Configuración de etiquetas y campos de entrada
        self.titulo = Label(self.root, text="Biblioteca de Juegos de Mesa", bg="#9C55EB", font=("Arial", 12, "bold"), fg="thistle1", height=2, width=80) 
        self.titulo.grid(row=0, column=0, columnspan=6, padx=1, pady=1, sticky="nsew")
        
        self.servertitle = Label(self.root, text="Acceso al SERVIDOR", bg="dark gray", font=("Arial", 10, "bold"))
        self.servertitle.grid(row=0, column=10, sticky="nsew")
        
        # Etiquetas
        self.nombre = Label(self.root, text="NOMBRE", bg="dark gray")
        self.nombre.grid (row = 2, column=0, sticky="e")
        self.edad = Label(self.root, text="EDAD MIN. RECOMENDADA (años)", bg="dark gray")
        self.edad.grid (row = 2, column=2, sticky="e")
        self.cant = Label(self.root, text="CANT. MAX. DE JUGADORES", bg="dark gray")
        self.cant.grid (row = 4, column=0, sticky="e")
        self.duracion = Label(self.root, text="DURACION DE PARTIDA (min)", bg="dark gray")
        self.duracion.grid (row = 4, column=2, sticky="e")

        # Variables para almacenar datos y tipo de dato
        self.var_nombre = StringVar()
        self.var_edad = StringVar()
        self.var_cant = StringVar()
        self.var_duracion = StringVar()

        # Campos de entrada
        self.ing_nombre = Entry(self.root, textvariable=self.var_nombre)
        self.ing_nombre.grid(row=2, column=1)
        self.ing_edad = Entry(self.root, textvariable=self.var_edad)
        self.ing_edad.grid(row=2, column=3, sticky="e") 
        self.ing_cant = Entry(self.root, textvariable=self.var_cant)
        self.ing_cant.grid(row=4, column=1)
        self.ing_duracion = Entry(self.root, textvariable=self.var_duracion)
        self.ing_duracion.grid(row=4, column=3, sticky="e")

        # Configuración del Treeview
        self.tree = ttk.Treeview(self.root)
        self.tree["columns"] = ("column1", "column2", "column3", "column4")
        self.tree.column("#0", width=60, minwidth=60, anchor="center")
        self.tree.column("column1", width=200, minwidth=60, anchor="center")
        self.tree.column("column2", width=110, minwidth=60, anchor="center")
        self.tree.column("column3", width=150, minwidth=60, anchor="center")
        self.tree.column("column4", width=140, minwidth=60, anchor="center")

        self.tree.heading("#0", text="Nro. ID")
        self.tree.heading("column1", text="Nombre")
        self.tree.heading("column2", text="Edad min. Recomendada")
        self.tree.heading("column3", text="Cant. max. Jugadores")
        self.tree.heading("column4", text="Duracion partida (minutos)")
        self.tree.grid(row=16, column=0, columnspan=6, padx=1, pady=1, sticky="nsew")

        self.vista_refreshtree()  # Actualiza el treeview, permitiendo ver inicialmente valores ingresados en la base de datos.
        self.objeto_base = Crud(self.var_nombre,self.var_edad,self.var_cant,self.var_duracion,self.tree)
        
        # Configuracion de los Botones 
        self.boton_ing = Button(self.root, text="INGRESAR", command=lambda: self.vista_ingreso(), bg="#9063EB", font=("Arial", 10, "bold"), fg="thistle1", activebackground="#77EA80")
        self.boton_ing.grid(row=5 , column=0)
        self.boton_mod = Button(self.root, text="MODIFICAR", command=lambda: self.vista_modificar(), bg="#9063EB", font=("Arial", 10, "bold"), fg="thistle1", activebackground="#6AC5EB")
        self.boton_mod.grid(row=5, column=1)
        self.boton_bus = Button(self.root, text="BUSCAR", command=lambda: self.vista_buscar(), bg="#9063EB", font=("Arial", 10, "bold"), fg="thistle1", activebackground="#6AC5EB")
        self.boton_bus.grid(row=5, column=2)
        self.boton_elim = Button(self.root, text="ELIMINAR", command=lambda: self.vista_eliminar(), bg="#9063EB", font=("Arial", 10, "bold"), fg="thistle1", activebackground="#EB4D63")
        self.boton_elim.grid(row=5, column=3)
        self.prender = Button(self.root, text="PRENDER", command=lambda:self.vista_try_connection(), bg="#89DB32", font=("Arial", 10, "bold"), activebackground="#81F209")
        self.prender.grid(row=2, column=10)
        self.apagar = Button(self.root, text="APAGAR", command=lambda:self.vista_stop_server(), bg="#EB4D63", font=("Arial", 10, "bold"), activebackground="#F26809")
        self.apagar.grid(row=5, column=10)
        
        
    #Metodos Auxiliares
       
    def vista_ingreso(self,):
        """
        Ingresa un nuevo registro en la base de datos utilizando la clase Crud.
        """
        retorno_ing = Crud(self.var_nombre,self.var_edad,self.var_cant,self.var_duracion,self.tree)
        msj = retorno_ing.ingreso()
        showinfo("Ingreso de Datos", msj)
    
    def vista_modificar(self,):
        """
        Modifica el registro seleccionado en la base de datos utilizando la clase Crud.
        """      
        if self.tree.focus() == "":
            showerror("ERROR", "No selecciono el campo en el treeview")
        else:  
            retorno_mod = Crud(self.var_nombre,self.var_edad,self.var_cant,self.var_duracion,self.tree)
            txt = retorno_mod.modificar()
            showinfo("Modificacion", txt)
   
    def vista_eliminar(self,):
        """
        Elimina el registro seleccionado de la base de datos utilizando la clase Crud.
        """
        if self.tree.focus() == "":
            showerror("ERROR", "No selecciono el campo en el treeview")
        else:  
            retorno_eli = Crud(self.var_nombre,self.var_edad,self.var_cant,self.var_duracion,self.tree)
            texto = retorno_eli.eliminar()
            showinfo("Eliminacion", texto)
          
    def vista_refreshtree(self):
        """
        Actualiza los datos mostrados en el Treeview utilizando la clase Crud.
        """
        retorno_refr = Crud(self.var_nombre,self.var_edad,self.var_cant,self.var_duracion,self.tree)
        retorno_refr.refreshtree()
    
      
    def vista_buscar(self,):
        """
        Busca registros en la base de datos utilizando la clase Crud.
        """
        retorno_bus = Crud(self.var_nombre,self.var_edad,self.var_cant,self.var_duracion,self.tree) 
        rows = retorno_bus.buscar()
        if rows == "No":
            showerror("Error", "Completar con un valor valido")
        else:    
            for row in rows:  # Busca todos los elementos que tienen el mismo nombre.
                datos = "- Juego: ", row.nombre, "\n"" - Edad Recomend.(años): ", row.edad, "\n"" - Cant. Jug.: ", row.cant, "\n"" - Duracion(min): ", row.duracion
                showinfo("Datos Buscados", datos)
            
    def vista_try_connection(self, ):
        """
        Intenta realizar la conexion con el Servidor.
        """
        retorno_try = Servidor()
        retorno_try.try_connection()
        
    def vista_stop_server(self, ):
        """
        Realiza el cierre del Servidor.
        """
        retorno_stop = Servidor()
        retorno_stop.stop_server()
   