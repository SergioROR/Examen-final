from PyQt5 import QtWidgets, uic
from PyQt5 import QtCore
import os, json
from dotenv import load_dotenv
load_dotenv()
from groq import Groq


class Load_ventana_menu(QtWidgets.QDialog):
    def __init__(self, json_path):
        super().__init__()
        uic.loadUi("interfaces/ventana_menu.ui", self)

        self.json_path = json_path

        try:
            with open(self.json_path, "r") as f:
                self.datos = json.load(f)
        except:
            self.datos = {}

        self.his = self.datos.get("historial", [])

        self.cliente = Groq(api_key=os.getenv("GROQ_API_KEY"))

        self.setWindowFlag(QtCore.Qt.FramelessWindowHint)
        self.setWindowOpacity(1)

        self.btn_chat.clicked.connect(self.Chatear)
        self.btn_cerrar.clicked.connect(self.close)
        
        

    def guardar_json(self):
        self.datos["historial"] = self.his
        with open(self.json_path, "w") as f:
            json.dump(self.datos, f, indent=4)

    def Chatear(self):
        prompt = self.promt_chat.text().strip()
        if prompt == "":
            return

        self.his.append({"role": "user", "content": prompt})

        chat_completion = self.cliente.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=self.his
        )

        respuesta = chat_completion.choices[0].message.content

        self.his.append({"role": "assistant", "content": respuesta})

        self.guardar_json()

        texto_historial = ""
        for mensaje in self.his:
            rol = mensaje["role"].upper()
            contenido = mensaje["content"]
            texto_historial += f"{rol}: {contenido}\n\n"

        self.respuesta_chat.setPlainText(texto_historial)
        self.promt_chat.clear()
    
