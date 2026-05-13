import time
import pandas as pd

from config.config_reader import ConfigReader
from core.excel_manager import ExcelManager


class Procesador:

    def __init__(self, callback_progreso=None):

        self.callback_progreso = callback_progreso

    # -------------------------------------------------
    # EJECUTAR
    # -------------------------------------------------
    def ejecutar(self):

        MOSTRAR_DATAFRAME = True

        # -------------------------------------------------
        # LEER CONFIG
        # -------------------------------------------------
        config = ConfigReader()

        # Cargar config.ini
        if not config.cargar_config():
            return

        # Obtener valores
        ruta_excel_config = config.obtener(
            "EXCEL",
            "ruta_excel"
        )

        hoja = config.obtener(
            "EXCEL",
            "hoja"
        )

        fila_inicio = config.obtener_int(
            "EXCEL",
            "fila_inicio"
        )

        # -------------------------------------------------
        # RESOLVER RUTA REAL
        # -------------------------------------------------
        ruta_excel = config.resolver_ruta(
            ruta_excel_config
        )

        print(f"[Procesador] Ruta Excel: {ruta_excel}")

        # -------------------------------------------------
        # CARGAR EXCEL
        # -------------------------------------------------
        excel = ExcelManager(
            ruta_excel=ruta_excel,
            hoja=hoja,
            fila_inicio=fila_inicio
        )

        df = excel.cargar_datos()

        # -------------------------------------------------
        # MOSTRAR DATAFRAME
        # -------------------------------------------------
        if MOSTRAR_DATAFRAME:

            print("\n========== DATAFRAME ==========\n")

            pd.set_option("display.max_rows", None)
            pd.set_option("display.max_columns", None)
            pd.set_option("display.width", None)
            pd.set_option("display.max_colwidth", None)

            print(df)

        total = len(df)

        # -------------------------------------------------
        # RECORRER FILAS
        # -------------------------------------------------
        for indice, fila in df.iterrows():

            # Simulación de procesamiento
            time.sleep(0.001)

            actual = indice + 1

            # -------------------------------------------------
            # CALLBACK UI
            # -------------------------------------------------
            if self.callback_progreso:

                self.callback_progreso(
                    actual,
                    total,
                    "Procesando registros..."
                )

        return total