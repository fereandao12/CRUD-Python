from Conexion import *

#Clase clientes
class CClientes:

#metodos de la clase CClientes

    #metodo para mostrar los clientes
    def mostrarClientes():
        try:
            connect = CConexion.ConexionBaseDeDatos()
            cursor = connect.cursor()
            sql = "SELECT * FROM usuarios;"
            cursor.execute(sql)
            resultados = cursor.fetchall()
            connect.commit()
            connect.close()
            return resultados   
        
        except mysql.connector.Error as error:
            print("Error al mostrar los datos: {}".format(error))
            return None
        
    #metodo para ingresar clientes
    def ingresarCliente(nombres,apellidos,sexo):
        try:
            connect = CConexion.ConexionBaseDeDatos()
            cursor = connect.cursor()
            sql = "INSERT INTO usuarios (nombres, apellidos, sexo) VALUES (%s, %s, %s);"
            #La variable valores tiene que ser una tupla
            #Como minima expresion es: (valor,)
            #Las tuplas son listas inmutables, eso quiere decir que no se pueden modificar
            valores = (nombres,apellidos,sexo)
            cursor.execute(sql,valores)
            connect.commit()
            print(cursor.rowcount, "Registro insertado")
            connect.close()
        
        except mysql.connector.Error as error:
            print("Error al ingresar el cliente: {}".format(error))

    #metodo para modificar clientes
    def modificarCliente(id,nombres,apellidos,sexo):
        try:
            connect = CConexion.ConexionBaseDeDatos()
            cursor = connect.cursor()
            sql = "UPDATE usuarios SET nombres=%s, apellidos=%s, sexo=%s WHERE id=%s;"
            valores = (nombres,apellidos,sexo,id)
            cursor.execute(sql,valores)
            connect.commit()
            print(cursor.rowcount, "Registro actualizado")
            connect.close()
        
        except mysql.connector.Error as error:
            print("Error al modificar el cliente: {}".format(error))

    #metodo para eliminar clientes
    def eliminarCliente(id):
        try:
            connect = CConexion.ConexionBaseDeDatos()
            cursor = connect.cursor()
            sql = "DELETE FROM usuarios WHERE usuarios.id=%s;"
            valores = (id,)
            cursor.execute(sql,valores)
            connect.commit()
            print(cursor.rowcount, "Registro eliminado")
            connect.close()
        
        except mysql.connector.Error as error:
            print("Error al eliminar el cliente: {}".format(error))