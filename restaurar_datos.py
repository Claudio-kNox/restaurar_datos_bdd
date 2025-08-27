import pandas as pd
import pyodbc
import sys
import os

# ==== CONFIGURACIÓN ====
SERVIDOR = "localhost\\SQLEXPRESS"   # Cambia por tu servidor
BASE_DATOS = "DATOS_PRUEBA"         # Cambia por tu base de datos
USUARIO = "sa"                       # Cambia si usas autenticación SQL
PASSWORD = "Toxopl4smos!s"             # Cambia por tu clave
TABLA_DESTINO = "CLIENTE"            # Tabla donde se insertarán los datos

# ==== FUNCIÓN PRINCIPAL ====
def restaurar_datos(ruta_archivo):
    try:
        # 1️⃣ Detectar tipo de archivo y cargar datos
        extension = os.path.splitext(ruta_archivo)[1].lower()
        if extension == ".csv":
            df = pd.read_csv(ruta_archivo, encoding="utf-8")
        elif extension in [".xls", ".xlsx"]:
            df = pd.read_excel(ruta_archivo)
        else:
            raise ValueError("Formato de archivo no soportado. Usa CSV o Excel.")

        print(f"✅ Archivo cargado con {len(df)} registros.")

        # 2️⃣ Conectar a SQL Server
        conexion = pyodbc.connect(
            f"DRIVER={{ODBC Driver 17 for SQL Server}};"
            f"SERVER={SERVIDOR};DATABASE={BASE_DATOS};UID={USUARIO};PWD={PASSWORD}"
        )
        cursor = conexion.cursor()

        # 3️⃣ Insertar datos fila por fila
        for index, fila in df.iterrows():
            try:
                # Ajusta los nombres de columnas según tu tabla
                cursor.execute(
                    f"""
                    INSERT INTO {TABLA_DESTINO} (columna1, columna2, columna3)
                    VALUES (?, ?, ?)
                    """,
                    fila["columna1"],
                    fila["columna2"],
                    fila["columna3"]
                )
            except Exception as e:
                print(f"⚠️ Error en fila {index+1}: {e}")

        # 4️⃣ Confirmar cambios
        conexion.commit()
        print("✅ Datos restaurados correctamente.")

    except FileNotFoundError:
        print("❌ El archivo no fue encontrado.")
    except pyodbc.Error as e:
        print(f"❌ Error de base de datos: {e}")
    except Exception as e:
        print(f"❌ Error general: {e}")
    finally:
        try:
            conexion.close()
        except:
            pass

# ==== EJECUCIÓN ====
if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Uso: python restaurar.py archivo.csv")
    else:
        archivo_origen = sys.argv[1]
        restaurar_datos(archivo_origen)
