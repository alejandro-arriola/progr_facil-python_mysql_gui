import customtkinter as ctk
from CTkMessagebox import CTkMessagebox
import os
from PIL import Image
import bd.base_datos as sqlbd
import bd.muh_database as muh_db
import tkinter as tk
from urllib.request import urlopen, Request
from io import BytesIO

#CONFIGURACIONES GLOBALES
#rutas
carpeta_principal = os.path.dirname(os.path.abspath(__file__))
carpeta_imagenes = os.path.join(carpeta_principal, "imagenes")

#base de datos
base_datos = sqlbd.BaseDatos(**sqlbd.acceso_bd)
muh_database = muh_db.MuhDatabase()

#modo de color y tema
ctk.set_appearance_mode("System")
ctk.set_default_color_theme("blue")

#fuentes del programa
fuente_widgets = ("Railway", 14, tk.font.BOLD)

class Login:
    def __init__(self):
        self.root = ctk.CTk()
        self.root.title("Login")
        self.root.iconbitmap(os.path.join(carpeta_imagenes, "logo.ico"))
        self.root.geometry("250x450")
        self.root.resizable(False, False)

        logo = ctk.CTkImage(Image.open(os.path.join(carpeta_imagenes, "logo.png")), size=(150, 150))
        ctk.CTkLabel(master = self.root, image=logo, text="").pack(pady=20)

        ctk.CTkLabel(self.root, text="Usuario:").pack(pady=5)
        self.usuario = ctk.CTkEntry(self.root)
        self.usuario.insert(0, base_datos.user if base_datos.user else "")
        self.usuario.bind("<Button-1>", lambda e: self.usuario.delete(0,'end'))
        self.usuario.pack(pady=5)

        ctk.CTkLabel(self.root, text="Contraseña:").pack(pady=5)
        self.contrasena = ctk.CTkEntry(self.root, show="*")
        self.contrasena.insert(0, base_datos.password if base_datos.password else "")
        self.contrasena.bind("<Button-1>", lambda e: self.contrasena.delete(0,'end'))
        self.contrasena.pack(pady=5)

        ctk.CTkButton(self.root, text="Iniciar sesión", command=self.iniciar_sesion).pack(pady=20)

        self.info_login = ctk.CTkLabel(self.root, text="")
        self.info_login.pack()

        self.root.mainloop()

    def iniciar_sesion(self):
        usuario = self.usuario.get()
        contrasena = self.contrasena.get()

        if base_datos.login(usuario, contrasena):
            self.info_login.configure(text="Acceso concedido")
            self.root.withdraw()
            VentanaOpciones(self.root)
        else:
            self.info_login.configure(text="Acceso denegado 🗿")

class FuncionesPrograma:
    def __generar_ventana_base(self, titulo, icono):
        ventana = ctk.CTkToplevel()
        ventana.title(titulo)
        ventana.iconbitmap(os.path.join(carpeta_imagenes, icono))
        ventana.grab_set()
        return ventana

    def w_crud(self):
        ventana = self.__generar_ventana_base("CRUD", "logo.ico")

        #Registrar region
        self.marco_agregar = ctk.CTkFrame(ventana, width=800, height=300)
        self.marco_agregar.pack(pady=10, padx=10)

        self.lblNombre = ctk.CTkLabel(self.marco_agregar, text="Agregar", font=fuente_widgets)
        self.lblNombre.grid(row=0, column=0, columnspan=2, padx=10, pady=5)

        ctk.CTkLabel(self.marco_agregar, text="Nombre:").grid(row=1, column=0, padx=10, pady=5, sticky="w")
        self.entry_nombre = ctk.CTkEntry(self.marco_agregar)
        self.entry_nombre.grid(row=1, column=1, padx=10, pady=5)

        ctk.CTkLabel(self.marco_agregar, text="URL Image:").grid(row=2, column=0, padx=10, pady=5, sticky="w")
        self.entry_url_image = ctk.CTkEntry(self.marco_agregar)
        self.entry_url_image.grid(row=2, column=1, padx=10, pady=5)

        def registrar():
            nombre = self.entry_nombre.get()
            url_image = self.entry_url_image.get()
            if not nombre.strip() or not url_image.strip():
                CTkMessagebox(title="Error", message="Faltan datos", icon="warning")
                return
            
            resultado = muh_database.insert_record(nombre, url_image)
            if resultado:
                CTkMessagebox(title="Éxito", message="Registro agregado correctamente.", icon="info")
                self.entry_nombre.delete(0, ctk.END)
                self.entry_url_image.delete(0, ctk.END)
            else:
                CTkMessagebox(title="Error", message="No se pudo agregar el registro.", icon="error")

        ctk.CTkButton(self.marco_agregar, text="Agregar", command=registrar).grid(row=3, column=0, columnspan=2, padx=10, pady=10)

        #Eliminar region
        self.marco_eliminar = ctk.CTkFrame(ventana, width=800, height=200)
        self.marco_eliminar.pack(pady=10, padx=10)
        self.lblEliminar = ctk.CTkLabel(self.marco_eliminar, text="Eliminar", font=fuente_widgets)
        self.lblEliminar.grid(row=0, column=0, columnspan=2, padx=10, pady=5)
        self.lblIdEliminar = ctk.CTkLabel(self.marco_eliminar, text="ID del registro a eliminar:")
        self.lblIdEliminar.grid(row=1, column=0, padx=10, pady=5, sticky="w")
        self.entry_id_eliminar = ctk.CTkEntry(self.marco_eliminar)
        self.entry_id_eliminar.grid(row=1, column=1, padx=10, pady=5)

        def eliminar():
            id_eliminar = self.entry_id_eliminar.get().strip()

            if not id_eliminar:
                CTkMessagebox(title="Error", message="Faltan datos", icon="warning")
                return
            try:
                id_eliminar = int(id_eliminar)
            except ValueError:
                CTkMessagebox(title="Error", message="El ID debe ser un número entero.", icon="warning")
                return
            
            resultado = muh_database.delete_record(id_eliminar)
            if resultado:
                CTkMessagebox(title="Éxito", message="Registro eliminado correctamente.", icon="info")
                self.entry_id_eliminar.delete(0, ctk.END)
            else:
                CTkMessagebox(title="Error", message="No se pudo eliminar el registro.", icon="info")

        ctk.CTkButton(self.marco_eliminar, text="Eliminar", command=eliminar).grid(row=2, column=0, columnspan=2, padx=10, pady=10)

        #Actualizar region
        self.marco_actualizar = ctk.CTkFrame(ventana, width=800, height=300)
        self.marco_actualizar.pack(pady=10, padx=10)
        self.lblActualizar = ctk.CTkLabel(self.marco_actualizar, text="Actualizar", font=fuente_widgets)
        self.lblActualizar.grid(row=0, column=0, columnspan=2, padx=10, pady=5)
        self.lblIdActualizar = ctk.CTkLabel(self.marco_actualizar, text="ID del registro a actualizar:")
        self.lblIdActualizar.grid(row=1, column=0, padx=10, pady=5, sticky="w")
        self.entry_id_actualizar = ctk.CTkEntry(self.marco_actualizar)
        self.entry_id_actualizar.grid(row=1, column=1, padx=10, pady=5)
        ctk.CTkLabel(self.marco_actualizar, text="Nuevo Nombre:").grid(row=2, column=0, padx=10, pady=5, sticky="w")
        self.entry_nuevo_nombre = ctk.CTkEntry(self.marco_actualizar)
        self.entry_nuevo_nombre.grid(row=2, column=1, padx=10, pady=5)
        ctk.CTkLabel(self.marco_actualizar, text="Nueva URL Image:").grid(row=3, column=0, padx=10, pady=5, sticky="w")
        self.entry_nueva_url_image = ctk.CTkEntry(self.marco_actualizar)
        self.entry_nueva_url_image.grid(row=3, column=1, padx=10, pady=5)

        def actualizar():
            if self.entry_id_actualizar.get().strip() == "":
                CTkMessagebox(title="Error", message="Ingrese ID", icon="warning")
                return
            try:
                int(self.entry_id_actualizar.get().strip())
            except ValueError:
                CTkMessagebox(title="Error", message="El ID debe ser un número entero.", icon="warning")
                return
            
            if self.entry_nuevo_nombre.get().strip() == "" and self.entry_nueva_url_image.get().strip() == "":
                CTkMessagebox(title="Error", message="Debe ingresar nuevo nombre y/o nueva URL de imagen", icon="warning")
                return

            id_actualizar = self.entry_id_actualizar.get().strip()
            nuevo_nombre = self.entry_nuevo_nombre.get().strip()
            nueva_url_image = self.entry_nueva_url_image.get().strip()
            
            resultado = muh_database.update_record(id_actualizar, nuevo_nombre, nueva_url_image)
            if resultado:
                CTkMessagebox(title="Éxito", message="Registro actualizado correctamente.", icon="info")
                self.entry_id_actualizar.delete(0, ctk.END)
                self.entry_nuevo_nombre.delete(0, ctk.END)
                self.entry_nueva_url_image.delete(0, ctk.END)
            else:
                CTkMessagebox(title="Error", message="No se pudo actualizar el registro.", icon="warning")
        
        ctk.CTkButton(self.marco_actualizar, text="Actualizar", command=actualizar).grid(row=4, column=0, columnspan=2, padx=10, pady=10)

    def w_ver_registros(self):
        ventana = self.__generar_ventana_base("Registros", "logo.ico")
        self.marco = ctk.CTkFrame(ventana)
        self.marco.pack(pady=10, padx=10)
        self.texto = ctk.CTkTextbox(
                self.marco, 
                font=fuente_widgets,
                width=800,
                height=600
                )
        self.texto.pack(padx=10, pady=10)

        #mostrar registros
        self.resultado = muh_database.select_all()
        for registro in self.resultado:
            self.texto.insert(ctk.END, f"{registro}\n")
    
    def w_ver_imagen(self):
        ventana = self.__generar_ventana_base("Ver imagen", "logo.ico")
        ventana.resizable(False, False)

        def __mostrar_imagen():
            id_image = self.id_control.get()
            self.resultado = muh_database.return_imageurl_by_id(id_image)

            if self.resultado is None:
                etiqueta_imagen.configure(text="No se encontró la imagen o URL no válida.")
                etiqueta_imagen.image = None
                return
            
            try:
                url_or_path = self.resultado
                # si es una URL, descargarla; si no, abrir localmente
                if isinstance(url_or_path, str) and url_or_path.lower().startswith(("http://", "https://")):
                    req = Request(url_or_path, headers={"User-Agent": "Mozilla/5.0"})
                    with urlopen(req) as resp:
                        data = resp.read()
                    img = Image.open(BytesIO(data))
                else:
                    img = Image.open(url_or_path)

                # Calculate aspect ratio and fit to screen
                img_width, img_height = img.size
                max_width, max_height = 300, 300
                
                # Calculate scaling to fit within bounds while maintaining aspect ratio
                scale = min(max_width / img_width, max_height / img_height)
                new_size = (int(img_width * scale), int(img_height * scale))
                
                imagen = ctk.CTkImage(img, size=new_size)
                etiqueta_imagen.configure(image=imagen, text="")
                etiqueta_imagen.image = imagen  # mantener referencia
            except Exception as e:
                etiqueta_imagen.configure(text=f"Error al cargar imagen: {e}")
                etiqueta_imagen.image = None

        marco = ctk.CTkFrame(ventana)
        marco.pack(pady=10, padx=10)

        ctk.CTkLabel(marco, text="ID de la imagen:").pack(padx=10, pady=10)
        self.id_control = tk.StringVar()
        ctk.CTkEntry(marco,
                     font=fuente_widgets, 
                     width=200,
                     textvariable=self.id_control
                     ).pack(padx=10, pady=10)
    
        btn_mostrar = ctk.CTkButton(marco, 
                                      text="Mostrar imagen",
                                      command=__mostrar_imagen)
        btn_mostrar.pack(padx=10, pady=10)

        etiqueta_imagen = ctk.CTkLabel(marco, text="")
        etiqueta_imagen.pack(padx=10, pady=10)

    def w_respaldar_bd(self):
        CTkMessagebox(title="Respaldar base de datos", 
                      message=base_datos.respaldar_bd(sqlbd.acceso_bd['database']),
                      icon="info")

objeto_funciones = FuncionesPrograma()

class VentanaOpciones:
     def __init__(self, root):
        self.top = ctk.CTkToplevel(root)
        self.top.title("Opciones")
        self.top.iconbitmap(os.path.join(carpeta_imagenes, "logo.ico"))

        botones = {
            "crud": objeto_funciones.w_crud,
            "Ver registros": objeto_funciones.w_ver_registros,
            "Ver imagen": objeto_funciones.w_ver_imagen,
            "Respaldar base de datos": objeto_funciones.w_respaldar_bd,
        }

        for i, texto in enumerate(botones):
            button = ctk.CTkButton(
                master=self.top,
                text=texto,
                height=25,
                width=200,
                command=botones[texto]
            )
            button.grid(row=i // 3, column=i % 3, padx=5, pady=5)

        self.top.protocol("WM_DELETE_WINDOW", root.destroy)
