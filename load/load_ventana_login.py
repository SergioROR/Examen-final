from PyQt5 import QtWidgets,uic
from load.load_ventana_menu import Load_ventana_menu
from load.load_ventana_registro import Load_ventana_registro,buscarUsuario

class Load_ventana_login(QtWidgets.QDialog):
    def __init__(self):
        super().__init__()
        #cargar la interfaz UI
        uic.loadUi("interfaces/ventana_login.ui",self)
        #Maximizar la ventana
        self.showMaximized()

        #Crear las conexiones para los eventos del menu
        self.btn_registrarse.clicked.connect(self.abrirVentanaRegistro)

        self.btn_login.clicked.connect(self.abrirVentanamenu)
        

    def abrirVentanamenu(self):
        usuario = self.usuarioLine.text().strip()
        contraseña = self.contraLine.text().strip()
        validacion = buscarUsuario(usuario,contraseña)
        if validacion != None:
            json_usuario = validacion["json"]
            self.basicos = Load_ventana_menu(json_usuario)
            self.basicos.exec_()
            self.usuarioLine.clear()
            self.contraLine.clear()
        
        else:
            self.aviso.setText("Usuario no registrado")
            self.usuarioLine.clear()
            self.contraLine.clear()

    def abrirVentanaRegistro(self):
        self.basicos = Load_ventana_registro()
        self.basicos.exec_()
        