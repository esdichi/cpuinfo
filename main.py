import subprocess
import platform

# Ejecuta el comando wmic de forma segura a través de subprocess
resultado = subprocess.check_output("wmic cpu get name", shell=True)

# Decodifica la salida de bytes a texto y limpia los saltos de línea basura de Windows
lineas = resultado.decode("utf-8", errors="ignore").strip().split("\n")

# Tomamos la última línea de la salida (la que contiene el nombre real del microprocesador)
procesador = lineas[-1].strip()

# Bloque de impresión final
print("=" * 50)
print(f"Sistema Operativo: {platform.system()} {platform.release()}")
print(f"Microprocesador:   {procesador}")
print("=" * 50)
