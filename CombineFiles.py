import pandas as pd
import os

#Ruta de la carpeta en donde estan los archivos
carpeta ='Automatizacion'

#Nombre del archivo final combinado
archivo_salida='Products_Shopify.csv'

dataframes=[]

for archivo in os.listdir(carpeta):
    if archivo.endswith('.csv') and archivo.startswith('products_filtrated_pag'):
        ruta_archivo=os.path.join(carpeta,archivo)
        df=pd.read_csv(ruta_archivo)
        dataframes.append(df)


#concatenar todos los dataframes en uno solo
df_combinado=pd.concat(dataframes,ignore_index=True)

#Eliminar duplicados por el campo Variant SKU
df_combinado=df_combinado.drop_duplicates(subset='Variant SKU')

#Guardar el archivo combinado
df_combinado.to_csv(os.path.join(carpeta,archivo_salida),index=False)


print("✅ Archivos combinados exitosamente y duplicados eliminados.")
print(f"📁 Archivo generado: {os.path.join(carpeta, archivo_salida)}")


