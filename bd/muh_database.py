import mysql.connector
import os

class MuhDatabase:
    def __init__(self):
        self.host = "localhost"
        self.user = os.environ.get("MySQL_User")
        self.password = os.environ.get("MySQL_Pass")
        self.database = os.environ.get("MySQL_DB")
        self.table = os.environ.get("MySQL_Table")
        self.colName = "nombre"
        self.colUrlImage = "url_image"

    def __open_connection(self):
        self.conexion = mysql.connector.connect(
            host=self.host,
            user=self.user,
            password=self.password,
            database=self.database
        )
        self.cursor = self.conexion.cursor()
    
    def __close_connection(self):
        self.cursor.close()
        self.conexion.close()

    def select_all(self):
        try:
            self.__open_connection()
            sql = f"SELECT * FROM {self.table};"
            self.cursor.execute(sql)
            resultados = self.cursor.fetchall()
            return resultados
        except mysql.connector.Error as err:
            print(f"Error al consultar la base de datos: {err}")
            return []
        finally:
            self.__close_connection()
    
    def return_imageurl_by_id(self, image_id):
        flag = False

        try:
            if not isinstance(int(image_id), int):
                return None
    
            self.__open_connection()
            sql = f"SELECT {self.colUrlImage} FROM {self.table} WHERE id = {image_id};"
            self.cursor.execute(sql)
            resultado = self.cursor.fetchone()
            if resultado:
                return resultado[0]
            else:
                return None
        except mysql.connector.Error as err:
            print(f"Error al consultar la base de datos: {err}")
            return None
        except ValueError:
            print("El ID proporcionado no es un entero válido.")
            flag = True
            return None
        finally:
            if not flag:
                self.__close_connection()

    def insert_record(self, name, url_image):
        if name is None or url_image is None:
            return None
        
        try:
            self.__open_connection()
            sql = f"INSERT INTO {self.table} ({self.colName}, {self.colUrlImage}) VALUES (%s, %s);"
            values = (name, url_image)
            self.cursor.execute(sql, values)
            self.conexion.commit()
            return self.cursor.lastrowid
        except mysql.connector.Error as err:
            print(f"Error al insertar el registro: {err}")
            return None
        finally:
            self.__close_connection()
    
    def delete_record(self, record_id):
        try:
            self.__open_connection()
            sql = f"DELETE FROM {self.table} WHERE id = %s;"
            values = (record_id,)
            self.cursor.execute(sql, values)
            self.conexion.commit()
            return self.cursor.rowcount > 0
        except mysql.connector.Error as err:
            print(f"Error al eliminar el registro: {err}")
            return False
        finally:
            self.__close_connection()

    def update_record(self, record_id, new_name, new_url_image):
        try:
            self.__open_connection()

            if new_url_image.strip() == "":
                sql = f"UPDATE {self.table} SET {self.colName} = %s WHERE id = %s;"
                values = (new_name, record_id)
            elif new_name.strip() == "":
                sql = f"UPDATE {self.table} SET {self.colUrlImage} = %s WHERE id = %s;"
                values = (new_url_image, record_id)
            else:
                sql = f"UPDATE {self.table} SET {self.colName} = %s, {self.colUrlImage} = %s WHERE id = %s;"
                values = (new_name, new_url_image, record_id)
            
            self.cursor.execute(sql, values)
            self.conexion.commit()

            return self.cursor.rowcount > 0
        except mysql.connector.Error as err:
            print(f"Error al actualizar el registro: {err}")
            return False
        finally:
            self.__close_connection()