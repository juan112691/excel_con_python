import os
import sys
import configparser
from tkinter import messagebox


class ConfigReader:

    def __init__(self):

        self.base_path = self.obtener_ruta_base()

        self.config_path = os.path.join(
            self.base_path,
            "config.ini"
        )

        self.config = configparser.ConfigParser()

    # -------------------------------------------------
    # OBTENER RUTA BASE
    # -------------------------------------------------
    def obtener_ruta_base(self):

        if getattr(sys, 'frozen', False):

            return os.path.dirname(sys.executable)

        return os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

    # -------------------------------------------------
    # CARGAR CONFIG
    # -------------------------------------------------
    def cargar_config(self):

        if not os.path.exists(self.config_path):

            messagebox.showerror(
                "Error",
                f"No se encontró:\n{self.config_path}"
            )

            return False

        self.config.read(
            self.config_path,
            encoding="utf-8"
        )

        return True

    # -------------------------------------------------
    # OBTENER STRING
    # -------------------------------------------------
    def obtener(self, seccion, clave):

        return self.config.get(seccion, clave)

    # -------------------------------------------------
    # OBTENER INTEGER
    # -------------------------------------------------
    def obtener_int(self, seccion, clave):

        return self.config.getint(seccion, clave)

    # -------------------------------------------------
    # RESOLVER RUTA
    # -------------------------------------------------
    def resolver_ruta(self, ruta_config):

        if os.path.isabs(ruta_config):

            return ruta_config

        return os.path.join(
            self.base_path,
            ruta_config
        )