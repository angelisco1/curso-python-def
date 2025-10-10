import sys
import os
import subprocess

print(sys.path)

print(os.getcwd())
ruta_files = os.getcwd() + "/files"
with os.scandir(ruta_files) as entries:
    lista_entries = [entry for entry in entries]

    for entry in lista_entries:
        print(f"{"File" if entry.is_file() else "Folder"}: {entry.name}")

    lista_names = [entry.name for entry in lista_entries]
    print(lista_names)
    if "carpeta2" not in lista_names:
        os.mkdir(ruta_files + "/carpeta2")
        # os.makedirs(ruta_files + "/carpeta3/carpeta2")
        print("Carpeta2 creada")
    else:
        print("Ya está creada")

print(sys.argv)
# import argparse

resultado = subprocess.run(
    ["dir", "/a"],
    shell=True,
    text=True,
    capture_output=True,
)
print(resultado.stdout)

resultado = subprocess.run(
    ["dir", "/a", "no-existe"],
    shell=True,
    text=True,
    capture_output=True,
)
print(resultado.stderr)

# dir files | findstr carpeta
proceso1 = subprocess.Popen(
    ["dir", "files"],
    stdout=subprocess.PIPE,
    shell=True,
    text=True,
)
proceso2 = subprocess.Popen(
    ["findstr", "carpeta"],
    stdin=proceso1.stdout,
    stdout=subprocess.PIPE,
    shell=True,
    text=True,
)

resultado, err = proceso2.communicate()
print("Salida: ", resultado)
print("Error: ", err)