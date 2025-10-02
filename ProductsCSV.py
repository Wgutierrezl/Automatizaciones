import pandas as pd

input_path = "ArchivesCSV/productsshopify.csv"
output_path = "Automatizacion/products_filtrated_final03.csv"

columnas_deseadas = ['Title', 'Variant Price', 'Variant SKU','Status']

try:
    df = pd.read_csv(input_path)

    print("✅ CSV leído correctamente.\n")
    print("🔍 Primeras filas:")
    print(df.head())
    print("\n📌 Columnas disponibles:")
    print(df.columns.tolist())

    df_filtrado = df[columnas_deseadas]

    # Eliminar filas completamente vacías
    df_filtrado = df_filtrado.dropna(how='all')

    # Filtrar solo productos activos
    df_filtrado = df_filtrado[df_filtrado['Status'].str.lower() == 'active']

    # Quitar duplicados por SKU (mantiene la primera aparición)
    df_filtrado = df_filtrado.drop_duplicates(subset=['Variant SKU'], keep='first')

    df_filtrado.to_csv(output_path, index=False)

    print(f"Archivo generado exitosamente sin SKUs repetidos: {output_path}")

except FileNotFoundError:
    print("❌ No se ha logrado leer el archivo CSV.")
except Exception as e:
    print(f"❌ Error inesperado: {e}")
