from PyQt5 import QtWidgets,uic
from PyQt5 import QtCore
import os, json
import sqlite3 as sql
import os


BASE = os.path.dirname(os.path.abspath(__file__))
DB = os.path.join(BASE, "inteligencia.db")

def crearTablas():
    with sql.connect(DB) as conexion:
        cursor = conexion.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS usuarios (
                id_usuario INTEGER PRIMARY KEY AUTOINCREMENT,
                usuario TEXT,
                contraseña TEXT,
                json TEXT
            )
        """)

def insertarDetalleUsuario(usuario, contraseña, json=None):
    with sql.connect(DB) as conexion:
        cursor = conexion.cursor()
        cursor.execute(
            "INSERT INTO usuarios (usuario, contraseña,json) VALUES (?, ?, ?)",
            (usuario, contraseña, json)  
        )
        conexion.commit()
        

def buscarUsuario(usuario, contraseña):
    with sql.connect(DB) as conexion:
        cursor = conexion.cursor()
        cursor.execute("""
            SELECT id_usuario, usuario, json
            FROM usuarios
            WHERE usuario = ? AND contraseña = ?
        """, (usuario, contraseña))

        resultado = cursor.fetchone()

        if resultado is None:
            return None

        id_db, usuario_db, json = resultado

        return {
            "id": id_db,
            "usuario": usuario_db,
            "json": json
        }


class Load_ventana_registro(QtWidgets.QDialog):
    def __init__(self):
        super().__init__()
        #cargar la interfaz UI
        uic.loadUi("interfaces/ventana_registro.ui",self)
        self.show()
        self.setWindowFlag(QtCore.Qt.FramelessWindowHint)
        self.setWindowOpacity(1)
        self.btn_registrarse.clicked.connect(self.Registrar)
        self.cerrarR.clicked.connect(self.accept)
        
    def Registrar(self):
        crearTablas()
        usuario = self.usuario_registro.text().strip()
        contraseña = self.contra_registro.text().strip()
        json = f"{usuario}.json"
        insertarDetalleUsuario(usuario,contraseña,json)
        self.accept()