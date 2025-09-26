# Importamos la librería pandas
import pandas as pd


# Nombre exacto del archivo de Excel
file = 'Formato_Diccionario_Datos.xlsx'


# Leemos el archivo Excel
# Especificamos el engine 'openpyxl' para mayor compatibilidad
df = pd.read_excel(file, engine='openpyxl')