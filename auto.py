import pandas as pd
from datetime import datetime, timedelta

# Leer el archivo con encabezado multinivel
df = pd.read_excel("Horarios.xlsx", engine="openpyxl", header=[0, 1])

# Unir encabezados en un solo nombre
df.columns = [f"{a} {b}".strip() if b else a for a, b in df.columns]

# Renombrar para algo más limpio
df = df.rename(columns={
    "Nombre Unnamed: 1_level_1": "Nombre",
    "Dept. Unnamed: 2_level_1": "Bodega",
    "Fecha Unnamed: 3_level_1": "Fecha",
    "Período1 IN": "Hora Entrada",
    "Período2 OUT": "Hora Salida"
})

# Filtrar columnas necesarias
df_filtrado = df[["Nombre", "Bodega", "Fecha", "Hora Entrada", "Hora Salida"]].copy()

# Convertir fecha
df_filtrado["Fecha"] = pd.to_datetime(df_filtrado["Fecha"], errors="coerce")

# Convertir horas (solo hora y minuto)
df_filtrado["Hora Entrada"] = pd.to_datetime(df_filtrado["Hora Entrada"], errors="coerce").dt.time
df_filtrado["Hora Salida"] = pd.to_datetime(df_filtrado["Hora Salida"], errors="coerce").dt.time

# Calcular horas trabajadas (0 si falta alguno) en formato HH:MM
def calcular_horas(hora_entrada, hora_salida):
    if pd.isna(hora_entrada) or pd.isna(hora_salida):
        return "00:00"
    formato = "%H:%M:%S"
    t1 = datetime.strptime(str(hora_entrada), formato)
    t2 = datetime.strptime(str(hora_salida), formato)
    horas = (t2 - t1).total_seconds() / 3600
    if horas < 0:  # cruza medianoche
        horas += 24
    horas_int = int(horas)
    minutos = int(round((horas - horas_int) * 60))
    return f"{horas_int:02d}:{minutos:02d}"

df_filtrado["Horas Día"] = df_filtrado.apply(lambda x: calcular_horas(x["Hora Entrada"], x["Hora Salida"]), axis=1)

# Calcular semana
df_filtrado["Semana"] = df_filtrado["Fecha"].dt.isocalendar().week

# Para el total semanal hay que volver a sumar como números
def horas_a_decimal(horas_str):
    h, m = map(int, horas_str.split(":"))
    return h + m/60

total_semanal = df_filtrado.copy()
total_semanal["Horas Num"] = total_semanal["Horas Día"].apply(horas_a_decimal)
total_semanal = total_semanal.groupby(["Nombre", "Semana"])["Horas Num"].sum().reset_index()

# Convertir nuevamente el total a HH:MM
def decimal_a_horas(horas):
    horas_int = int(horas)
    minutos = int(round((horas - horas_int) * 60))
    return f"{horas_int:02d}:{minutos:02d}"

total_semanal["Total Horas Semana"] = total_semanal["Horas Num"].apply(decimal_a_horas)
total_semanal.drop(columns=["Horas Num"], inplace=True)

# Guardar en dos hojas
with pd.ExcelWriter("resultado.xlsx") as writer:
    df_filtrado.to_excel(writer, index=False, sheet_name="Detalle")
    total_semanal.to_excel(writer, index=False, sheet_name="Resumen Semanal")

print("Archivo generado: resultado.xlsx")
