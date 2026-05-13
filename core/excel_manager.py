import pandas as pd


class ExcelManager:

    def __init__(self, ruta_excel, hoja, fila_inicio=1):

        self.ruta_excel = ruta_excel
        self.hoja = hoja
        self.fila_inicio = fila_inicio

    # -------------------------------------------------
    # CARGAR EXCEL
    # -------------------------------------------------
    def cargar_datos(self):

        print(f"\n[ExcelManager] Leyendo archivo:")
        print(self.ruta_excel)

        df = pd.read_excel(
            self.ruta_excel,
            sheet_name=self.hoja,
            engine="openpyxl",
            skiprows=self.fila_inicio - 1
        )

        print("[ExcelManager] Archivo cargado correctamente")

        return df