import threading
import tkinter as tk
from tkinter import ttk
from queue import Queue

from services.procesador import Procesador


class MainWindow:

    def __init__(self, root):

        self.root = root

        self.root.title("Familias Pricing - Automatización")
        self.root.geometry("500x250")
        self.root.resizable(False, False)

        self.queue = Queue()
        self.carga_real_iniciada = False
        self.crear_widgets()

        self.verificar_queue()

    # -------------------------------------------------
    # UI
    # -------------------------------------------------
    def crear_widgets(self):

        self.label_estado = tk.Label(
            self.root,
            text="Listo para ejecutar",
            font=("Arial", 12)
        )
        self.label_estado.pack(pady=10)

        self.progress = ttk.Progressbar(
            self.root,
            orient="horizontal",
            length=450,
            mode="determinate"
        )
        self.progress.pack(pady=10)

        self.label_contador = tk.Label(
            self.root,
            text="0 / 0 registros procesados"
        )
        self.label_contador.pack(pady=5)

        self.boton = tk.Button(
            self.root,
            text="Ejecutar proceso",
            width=25,
            command=self.ejecutar_en_hilo
        )
        self.boton.pack(pady=20)
    # -------------------------------------------------
    # INICIAR CARGA INDETERMINADA
    # -------------------------------------------------
    def iniciar_carga(self, mensaje="Cargando datos..."):

        self.label_estado.config(text=mensaje)

        # Cambiar a animación infinita
        self.progress.config(
            mode="indeterminate"
        )

        # Iniciar animación
        self.progress.start(10)
    # -------------------------------------------------
    # ANIMAR CARGA FAKE
    # -------------------------------------------------
    def animar_carga(self):

        if not self.animando:
            return

        valor = self.progress["value"]

        # avanzar lentamente hasta 90%
        if valor < 90:
            self.progress["value"] = valor + 1

        self.root.after(80, self.animar_carga)
    # -------------------------------------------------
    # DETENER CARGA INDETERMINADA
    # -------------------------------------------------
    def detener_carga(self, total):

        # Detener animación infinita
        self.progress.stop()

        # Cambiar a progreso real
        self.progress.config(
            mode="determinate"
        )

        # Reiniciar barra
        self.progress["value"] = 0

        # Configurar máximo
        self.progress["maximum"] = total

        self.root.update_idletasks()
    # -------------------------------------------------
    # EJECUTAR HILO
    # -------------------------------------------------
    def ejecutar_en_hilo(self):

        self.boton.config(state="disabled")

        self.iniciar_carga(
            "Leyendo Excel y preparando datos..."
        )

        hilo = threading.Thread(
            target=self.ejecutar_proceso,
            daemon=True
        )

        hilo.start()

    # -------------------------------------------------
    # PROCESO
    # -------------------------------------------------
    def ejecutar_proceso(self):

        procesador = Procesador(
            callback_progreso=self.actualizar_progreso
        )

        total = procesador.ejecutar()

        self.queue.put({
            "tipo": "finalizado",
            "mensaje": f"Proceso terminado ({total} registros)"
        })

    # -------------------------------------------------
    # CALLBACK PROGRESO
    # -------------------------------------------------
    def actualizar_progreso(self, actual, total, estado):

        self.queue.put({
            "tipo": "progreso",
            "actual": actual,
            "total": total,
            "estado": estado
        })

    # -------------------------------------------------
    # VERIFICAR QUEUE
    # -------------------------------------------------
    def verificar_queue(self):

        while not self.queue.empty():

            data = self.queue.get()
            #--------------------------------------------------
            # PROGRESO
            # -------------------------------------------------
            if data["tipo"] == "progreso":

                actual = data["actual"]
                total = data["total"]

                # ---------------------------------------------
                # CAMBIAR SOLO UNA VEZ
                # ---------------------------------------------
                if not self.carga_real_iniciada:

                    self.detener_carga(total)

                    self.carga_real_iniciada = True

                # ---------------------------------------------
                # ACTUALIZAR BARRA
                # ---------------------------------------------
                self.progress["value"] = actual

                porcentaje = int((actual / total) * 100)

                self.label_contador.config(
                    text=f"{actual} / {total} registros procesados ({porcentaje}%)"
                )

                self.label_estado.config(
                    text=data["estado"]
                )
            # -------------------------------------------------
            # FINALIZADO
            # -------------------------------------------------
            elif data["tipo"] == "finalizado":

                self.label_estado.config(
                    text=data["mensaje"]
                )

                # Restaurar cursor
                self.root.config(cursor="")

                self.boton.config(state="normal")
                self.carga_real_iniciada = False

        self.root.after(100, self.verificar_queue)