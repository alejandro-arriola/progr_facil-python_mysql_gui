# Practice Mini-Project: "PYTHON MASTERCLASS - Aprende a manejar MySQL con Python"

## Overview
Code-along project turned into a sandbox to practice Python + MySQL + TKinter. The original project was done in the video: ["PYTHON MASTERCLASS - Aprende a manejar MySQL con Python"](https://www.youtube.com/watch?v=Ca6BOvW6ZMM) by [Enrigue Barros Fernández](https://github.com/programacion-facil) (Programación Fácil). Because I turned it into a sandbox for practice, my code here is not a 1:1 copy of the code done in the video.

The app is about storing image URLs with a name, with the option to see the image and make a backup of the database.

- It starts with a "Login" window with the correct user and password already put so to log-in directly. The login is not meant to be serious, so it is not following patterns for secure login.
- Main window with four buttons to access the rest of the app.
  - __crud:__ Opens a windows for basic register-delete-update for the image URLs
  - __Ver registros:__ it calls a SELECT SQL command to see all entries of the table storing the image URLs.
  - __Ver imagen:__ a window to fetch and see the image by ID. In theory, if the URL passed is not a valid URL, it will attempt to open it as a local image.
  - __Respaldar base de datos:__ it creates a backup for the database inside the folder `bd/respaldos/`.

For the GUI it uses TKinter, CustomTKinter and CTkMessagebox (for the messageboxen)

## Structure
<img width="171" height="304" alt="image" src="https://github.com/user-attachments/assets/3be8be9d-8b87-4400-a910-466a2b5a1db2" />

__Notes:__
- Git did not push the folders `respaldos` and `imagenes` for some reason
- the init.py files are empty, but they were created in the video and never given an explicit use
- `base_datos.py` contains the class with the methods to deal with databases. This is the one used in this video, but I did not implemented everything from the video (only what I found interesting trying) and some code differs
- `muh_database.py` is a custom DB class for my own use of this project, since `base_datos.py` does not hold the methods required and the method for general SQL query was not working properly to me
- `tablas.py` contains data to create a table with `base_datos.py`
- `imagenes` folder is meant to contain `logo.ico` and `logo.rng` for the GUI
- `interfaz_grafica.py` deals with the GUI

## Screenshots

<table>
  <!-- Row 1 titles -->
  <tr>
    <th>Login</th>
    <th>Main</th>
  </tr>
  <!-- Row 1 images -->
  <tr>
    <td><img src="https://github.com/user-attachments/assets/f803c8a7-9cd4-4814-bf45-bfc1574f2026" width="250"></td>
    <td><img src="https://github.com/user-attachments/assets/5084733b-311e-4488-a61d-68ec2fe8de21" width="450"></td>
  </tr>

  <!-- Row 2 titles -->
  <tr>
    <th>CRUD</th>
    <th>Ver registros</th>
  </tr>
  <!-- Row 2 images -->
  <tr>
    <td><img src="https://github.com/user-attachments/assets/c68c4379-6e73-4696-a1bb-e00ab99359b6" width="250"></td>
    <td><img src="https://github.com/user-attachments/assets/aaf973c2-08b2-40f6-b960-9ed33f5c0a06" width="450"></td>
  </tr>

  <!-- Row 3 titles -->
  <tr>
    <th>Ver imagen</th>
    <th></th>
  </tr>
  <!-- Row 3 images -->
  <tr>
    <td><img src="https://github.com/user-attachments/assets/3abc2fad-6d0f-43a3-ad45-82878f421839" width="250"></td>
    <td></td>
  </tr>
</table>

## How to Run

- Install these if you have not already...
  - MySQL connector: `pip install mysql-connector-python`
  - PIL: `pip install Pillow`
  - CustomTKinter: `pip install customtkinter`
  - CTkMessagebox: `pip install ctkmessagebox`

  If you are having trouble with these commands, you might run them by adding `python -m ` or `python3 -m ` at the beginning of the command. 

- __In MySQL:__ create a DB with a single table. The attributes (columns) required can be found in the file `bd/tablas.py`

- In `base_datos.py` in the `acceso_bd` dictionary and `muh_database.py` under its constructor put all the SQL related data (like user and password) required to interact with your DB

- Clone this repo and add a `logo.ico` and `logo.png` if you wish inside `interfaz/imagenes/`.

- Open the repo in VS Code and run `app.py`

## Notes

- The app has some basic checks so it does not die that easily
- For some reason, the icon "error" from the CTkMessagebox was resulting in a glitch with CTkMessagebox vomiting all over itself, so I changed to "warning"


