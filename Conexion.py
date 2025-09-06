#pip install mysql-connector-python
import mysql.connector

#Clase conexion
class CConexion:
 def ConexionBaseDeDatos():
    try:
        #Trata de establecer la conexion
        conexion = mysql.connector.connect(user='root', password='', 
                                               host='localhost', 
                                               database='clientesdb', 
                                               port='3306')
        print("Conexion exitosa a la base de datos")

        #Retornar la conexion
        return conexion
        
    except mysql.connector.Error as error:
        print("Error de conexion a la base de datos: {}".format(error))

        return conexion

 ConexionBaseDeDatos()
  