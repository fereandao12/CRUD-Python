import tkinter as tk

from tkinter import *

from tkinter import ttk 
from tkinter import messagebox

from Clientes import *

from Conexion import *

class FormularioClientes:
 
 global textBoxId, textBoxNombres, textBoxApellidos, groupBox, tree, combo, base
 textBoxId = None
 textBoxNombres = None
 textBoxApellidos = None
 sexSelection = None
 groupBox = None
 tree = None
 combo = None
 base = None
    
def Formulario():

    global textBoxId, textBoxNombres, textBoxApellidos, combo, base, groupBox, tree

    try:
            base = Tk()
            base.geometry("1200x300")
            base.title("Formulario Python")
            
            groupBox = LabelFrame(base, text="Datos del Personal", padx=5, pady=5)
            groupBox.grid(row=0, column=0, padx=10, pady=10)

            labelId = Label(groupBox, text="Id:", width=13, font=("Arial", 12), anchor='w').grid(row=0, column=0)
            textBoxId = Entry(groupBox)
            textBoxId.grid(row=0, column=1)

            labelNombres = Label(groupBox, text="Nombres:", width=13, font=("Arial", 12), anchor='w').grid(row=1, column=0)
            textBoxNombres = Entry(groupBox)
            textBoxNombres.grid(row=1, column=1)

            labelApellidos = Label(groupBox, text="Apellidos:", width=13, font=("Arial", 12), anchor='w').grid(row=2, column=0)
            textBoxApellidos = Entry(groupBox)
            textBoxApellidos.grid(row=2, column=1)

            labelSexo = Label(groupBox, text="Sexo:", width=13, font=("Arial", 12), anchor='w').grid(row=3, column=0)
            sexSelection = tk.StringVar()
            combo = ttk.Combobox(groupBox, values=["Masculino", "Femenino"], textvariable=sexSelection)
            combo.grid(row=3, column=1)
            sexSelection.set("Masculino")

            Button(groupBox, text="Guardar", width=10, command=guardarRegistro).grid(row=4, column=0)
            Button(groupBox, text="Modificar", width=10, command=modificarRegistro).grid(row=4, column=1)
            Button(groupBox, text="Eliminar", width=10, command=eliminarRegistro).grid(row=4, column=2)

            groupBox = LabelFrame(base, text="Lista del Personal", padx=5, pady=5,)
            groupBox.grid(row=0, column=1, padx=5, pady=5)
            #Crear un Treeview

            #Configurar columnas
            tree = ttk.Treeview(groupBox, column=("Id", "NOmbres", "Apellidos", "Sexo"), show='headings', height=5)
            tree.column("#1", anchor=CENTER)
            tree.heading("#1", text="Id")

            tree.column("#2", anchor=CENTER)
            tree.heading("#2", text="Nombres")

            tree.column("#3", anchor=CENTER)
            tree.heading("#3", text="Apellidos")

            tree.column("#4", anchor=CENTER)
            tree.heading("#4", text="Sexo")

            #Agregar datos a la tabla
            #Mostrar la tabla

            for row in CClientes.mostrarClientes():
                 tree.insert('', 'end', values=row)

            #ejecutar la funcion de hacer click y mostrar el resultado en los entry
            tree.bind("<<TreeviewSelect>>", seleccionarRegistro)

            tree.pack()

            base.mainloop()

    except ValueError as error:  
            print("Error al mostrar la interfaz, error:{}".format(error))

def guardarRegistro():
    global textBoxId, textBoxNombres, textBoxApellidos, combo, base, groupBox, tree

    try:
         #verificar si los widgets estan inicializados
         if textBoxNombres is None or textBoxApellidos is None or combo is None:
             print("Los widgets no están inicializados.")
             return
         nombres = textBoxNombres.get()
         apellidos = textBoxApellidos.get()
         sexo = combo.get()

         CClientes.ingresarCliente(nombres, apellidos, sexo)
         messagebox.showinfo("Informacion", "los datos fueron guardados")

         actualizarTreeview()

         #limpiar datos

         textBoxNombres.delete(0, END)
         textBoxApellidos.delete(0, END)
         combo.set("Masculino")
    except ValueError as error:
         print("Error al ingresar los datos {}".format(error))
         
def actualizarTreeview():
    global tree
    
    try:
         #Borrar elementos actuales del treeview
         tree.delete(*tree.get_children())

         #obtener nuevos datos
         datos = CClientes.mostrarClientes()

         #insertar nuevos datos en el treeview
         for row in datos:
             tree.insert('', 'end', values=row)

        
    
    

    except ValueError as error:
         print("Error al actualizar el treeview: {}".format(error))
    
def seleccionarRegistro(event):
    try:
        #Obtener el item seleccionado
        itemSeleccionado = tree.focus()
        if itemSeleccionado:
             #obtener los valores por columna
             values = tree.item(itemSeleccionado)['values']

             #Establecer los valores en widgets
             textBoxId.delete(0, END)
             textBoxId.insert(0, values[0])
             textBoxNombres.delete(0, END)
             textBoxNombres.insert(0, values[1])
             textBoxApellidos.delete(0, END)
             textBoxApellidos.insert(0, values[2])
             combo.set(values[3])
    except ValueError as error:
         print("Error al seleccionar el registro: {}".format(error))

def modificarRegistro():
    
    global textBoxId, textBoxNombres, textBoxApellidos, combo, base, groupBox, tree

    try:
         #verificar si los widgets estan inicializados
         if textBoxId is None or textBoxNombres is None or textBoxApellidos is None or combo is None:
             print("Los widgets no están inicializados.")
             return
         id = textBoxId.get()
         nombres = textBoxNombres.get()
         apellidos = textBoxApellidos.get()
         sexo = combo.get()

         CClientes.modificarCliente(id, nombres, apellidos, sexo)
         messagebox.showinfo("Informacion", "los datos fueron modificados")

         actualizarTreeview()

         #limpiar datos
         textBoxId.delete(0, END)
         textBoxNombres.delete(0, END)
         textBoxApellidos.delete(0, END)
         combo.set("Masculino")
         
    except ValueError as error:
         print("Error al ingresar los datos {}".format(error))

def eliminarRegistro():

        global textBoxId, textBoxNombres, textBoxApellidos
        
        try:
             #verificar si los widgets estan inicializados
             if textBoxId is None:
                 print("Los widgets no están inicializados.")
                 return
             id = textBoxId.get()

             CClientes.eliminarCliente(id)
             messagebox.showinfo("Informacion", "los datos fueron eliminados")

             actualizarTreeview()

             #limpiar datos
             textBoxId.delete(0, END)
             textBoxNombres.delete(0, END)
             textBoxApellidos.delete(0, END)
             combo.set("Masculino")
             
        except ValueError as error:
                 print("Error al eliminar los datos {}".format(error))

Formulario()
