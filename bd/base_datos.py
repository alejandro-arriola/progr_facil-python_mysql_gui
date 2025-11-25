import mysql.connector
import os
import subprocess
import datetime

acceso_bd = { "host" : "localhost",
               "user" : os.environ.get("MySQL_User"),
               "password" : os.environ.get("MySQL_Pass"),
               "database" : os.environ.get("MySQL_DB")
               }

#rutas
carpeta_principal = os.path.dirname(os.path.abspath(__file__))
carpeta_respaldo = os.path.join(carpeta_principal, "respaldos")
 
#clases
class BaseDatos:
    #constructor
    def __init__(self, **kwargs):
        self.conexion = mysql.connector.connect(**kwargs)
        self.cursor = self.conexion.cursor()
        self.host = kwargs.get("host")
        self.user = kwargs.get("user")
        self.password = kwargs.get("password")
        self.conexion_cerrada = False
    
    #decoradores
    def conexion(func_param):
        def wrapper(self, *args, **kwargs):
            try:
                if self.conexion_cerrada:
                    self.conexion = mysql.connector.connect(
                        host=self.host,
                        user=self.user,
                        password=self.password
                    )
                    self.cursor = self.conexion.cursor()
                    self.conexion_cerrada = False
                return func_param(self, *args, **kwargs)
            except mysql.connector.Error as err:
                print(f"Error al conectar a la base de datos: {err}")
                return
            finally:
                if not self.conexion_cerrada:
                    self.cursor.close()
                    self.conexion.close()
                    self.conexion_cerrada = True
        return wrapper
    
        #funciones auxiliares
    
    #metodos auxiliares
    def existe_bd(self, nombre_bd):
        sql = f"SHOW DATABASES LIKE '{nombre_bd}';"
        self.cursor.execute(sql)
        resultado = self.cursor.fetchone()
        if not resultado:
            print(f"La base de datos '{nombre_bd}' no existe.")
            return False
        return True
    
    #metodos
    @conexion
    def consulta(self, sql):
        try:
            self.cursor.execute(sql)
            return self.cursor.fetchall()
        except mysql.connector.Error as err:
            print(f"Error en la consulta: {err}")  

    @conexion
    def mostrar_bd(self):
        self.cursor.execute("SHOW DATABASES;")
        self.resultado = self.cursor.fetchall()

    @conexion
    def crear_bd(self, nombre_bd):
        try:
            self.cursor.execute(f"CREATE DATABASE IF NOT EXISTS {nombre_bd};")
            print(f"Base de datos '{nombre_bd}' creada o ya existente.") 
        except mysql.connector.Error as err:
            print(f"Error al crear la base de datos: {err}")

    def respaldar_bd(self, nombre_bd):
        datetime_now = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        os.makedirs(carpeta_respaldo, exist_ok=True)
        dump_path = "mysqldump"
        cmd = [ 
            dump_path,
            f"--user={acceso_bd['user']}",
            f"--password={acceso_bd['password']}",
            "--databases",
            nombre_bd,
        ]
        out_file = os.path.join(carpeta_respaldo, f"{nombre_bd}_{datetime_now}.sql")
        with open(out_file, "wb") as out:
            try:
                subprocess.run(cmd, stdout=out, check=True)
                return f"Respaldo creado en: {out_file}" 
            except subprocess.CalledProcessError as e:
                return f"Error al crear el respaldo: {e}"

    @conexion
    def crear_tabla(self, nombre_bd, nombre_tabla, columnas):
        columnas_str = ""

        for columna in columnas:
            columnas_str += f"{columna['name']} {columna['type']}({columna['length']})"
            if columna['primary_key']:
                columnas_str += " PRIMARY KEY"
            if columna['auto_increment']:
                columnas_str += " AUTO_INCREMENT"
            if columna['not_null']:
                columnas_str += " NOT NULL"
            
            columnas_str += ",\n"
        
        columnas_str = columnas_str.rstrip(",\n")
        self.cursor.execute(f"USE {nombre_bd};")
        sql = f"CREATE TABLE IF NOT EXISTS {nombre_tabla} ({columnas_str});"
        self.cursor.execute(sql)
        self.conexion.commit()

    @conexion
    def eliminar_tabla(self, nombre_bd, nombre_tabla):
        self.cursor.execute(f"USE {nombre_bd};")
        sql = f"DROP TABLE IF EXISTS {nombre_tabla};"
        self.cursor.execute(sql)
        self.conexion.commit()

    @conexion
    def mostrar_tablas(self, nombre_bd):
        if(not self.existe_bd(nombre_bd)):
           return

        self.cursor.execute(f"USE {nombre_bd};")    
        self.cursor.execute("SHOW TABLES;")
        tablas = self.cursor.fetchall()
        for tabla in tablas:
            print(tabla[0])

    @conexion
    def insertar_registro(self, nombre_bd, nombre_tabla, registro):
        if(not self.existe_bd(nombre_bd)):
           return

        if not registro:
            print("No se proporcionaron datos para insertar.")
            return
        
        self.cursor.execute(f"USE {nombre_bd};")
        
        columnas = []
        valores = []
        
        for registro in registro:
            columnas.extend(registro.keys())
            valores.extend(registro.values())
        columnas_str = ''
        
        for columna in columnas:
            columnas_str += f"{columna}, "
        columnas_str = columnas_str.rstrip(", ")

        valores_str = ''

        for valor in valores:
            valores_str += f"'{valor}', "
        valores_str = valores_str.rstrip(", ")

        sql = f"INSERT INTO {nombre_tabla} ({columnas_str}) VALUES ({valores_str});"
        self.cursor.execute(sql)
        self.conexion.commit()
        print("Registro insertado correctamente.")

    @conexion
    def eliminar_registro(self, nombre_bd, nombre_tabla, condicion):
        if(not self.existe_bd(nombre_bd)):
           return
        
        if(not condicion or (isinstance(condicion, str) and condicion.strip() == "")):
            print("No se proporcionó una condición para eliminar el registro.")
            return

        self.cursor.execute(f"USE {nombre_bd};")
        sql = f"DELETE FROM {nombre_tabla} WHERE {condicion};"
        self.cursor.execute(sql)
        self.conexion.commit()
        print("Registro eliminado correctamente.")

    @conexion
    def actualizar_registro(self, nombre_bd, nombre_tabla, actualizaciones, condicion):
        if(not self.existe_bd(nombre_bd)):
           return

        self.cursor.execute(f"USE {nombre_bd};")
        
        actualizaciones_str = ''
        for columna, valor in actualizaciones.items():
            actualizaciones_str += f"{columna}='{valor}', "
        actualizaciones_str = actualizaciones_str.rstrip(", ")

        sql = f"UPDATE {nombre_tabla} SET {actualizaciones_str} WHERE {condicion};"
        self.cursor.execute(sql)
        self.conexion.commit()
        print("Registro actualizado correctamente.")

    def login(self, usuario, contrasena):
        if usuario == acceso_bd['user'] and contrasena == acceso_bd['password']:
            return True
        
        return False