import requests


# Funcion para clasificar textos
def classify(text):

    # Clave de acceso al proyecto
    key = "e23e30e0-e86a-11f1-b220-51a43cc1a74297b3dd24-13cf-4541-821d-61b9deed0a6c"

    # Direccion de clasificacion
    url = "https://machinelearningforkids.co.uk/api/scratch/" + key + "/classify"

    # Enviar el texto al modelo
    response = requests.get(url, params={"data": text}, timeout=30)

    # Comprobar si la solicitud fue exitosa
    response.raise_for_status()

    # Obtener los resultados en formato JSON
    results = response.json()

    return results


# Este bloque solo se ejecuta si corres modelo_AB.py directamente (para pruebas).
# Al importar classify desde la interfaz, NO se ejecuta.
if __name__ == "__main__":

    # Solicitar texto al usuario
    texto = input("Escribe un texto para clasificar: ")

    if texto.strip():

        try:
            # Enviar texto al modelo
            resultados = classify(texto)

            # Mostrar todas las coincidencias
            print("\nRESULTADOS DEL MODELO")

            for resultado in resultados:
                etiqueta = resultado["class_name"]
                confianza = resultado["confidence"]

                print(f"{etiqueta}: {confianza}%")

            # Obtener la categoria con mayor confianza
            mejor_resultado = resultados[0]

            print("\nRESULTADO PRINCIPAL")
            print("Etiqueta:", mejor_resultado["class_name"])
            print("Confianza:", mejor_resultado["confidence"], "%")

        except requests.exceptions.RequestException as error:
            print("Error de conexion:", error)

        except (ValueError, KeyError, IndexError) as error:
            print("Error al interpretar los resultados:", error)

    else:
        print("Debes escribir un texto.")