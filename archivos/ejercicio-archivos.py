# EJERCICIO: crear un archivo con el nombre y puntuación
# de las aplicaciones del tipo "Productivity" con una
# nota de los usuarios mayor a 3.8
import csv

with (open("files/apple_store.csv", "r", encoding="utf-8") as f1,
    open("files/resultados.csv", "w", encoding="utf-8", newline=""
         ) as f2):

    # cabeceras = f1.readline()
    # print(cabeceras)

    csv_reader = csv.DictReader(f1)
    cabeceras = csv_reader.fieldnames

    csv_writer = csv.DictWriter(f2, fieldnames=[
        "nombre", "puntos"])
    csv_writer.writeheader()

    for fila in csv_reader:
        if (fila["prime_genre"] == "Productivity" and
            float(fila["user_rating"]) > 3.8):
            csv_writer.writerow({
                "nombre": fila["track_name"],
                "puntos": fila["user_rating"],
            })