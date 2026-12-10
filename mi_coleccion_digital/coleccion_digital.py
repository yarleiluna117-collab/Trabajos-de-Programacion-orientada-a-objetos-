import os
import pickle

ARCHIVO_TEXTO = "coleccion.txt"
ARCHIVO_BINARIO = "estadisticas.bin"


def crear_archivos():
    try:
        if not os.path.exists(ARCHIVO_TEXTO):
            with open(ARCHIVO_TEXTO, "w", encoding="utf-8"):
                pass

        if not os.path.exists(ARCHIVO_BINARIO):
            with open(ARCHIVO_BINARIO, "wb") as archivo:
                pickle.dump({}, archivo)

    except OSError as error:
        print("Error al crear los archivos:", error)


def agregar_personaje():
    try:
        nombre = input("Nombre del personaje: ").strip()
        categoria = input("Videojuego: ").strip()
        creador = input("Creador: ").strip()
        anio = int(input("Año de lanzamiento: "))
        poder = int(input("Nivel de poder (1-100): "))
        rareza = int(input("Rareza (1-100): "))

        if not nombre or not categoria or not creador:
            raise ValueError("Los campos de texto no pueden estar vacíos.")
        if anio <= 0:
            raise ValueError("El año debe ser positivo.")
        if not 1 <= poder <= 100:
            raise ValueError("El poder debe estar entre 1 y 100.")
        if not 1 <= rareza <= 100:
            raise ValueError("La rareza debe estar entre 1 y 100.")

        with open(ARCHIVO_BINARIO, "rb") as archivo:
            estadisticas = pickle.load(archivo)

        identificador = str(len(estadisticas) + 1)

        with open(ARCHIVO_TEXTO, "a", encoding="utf-8") as archivo:
            archivo.write(
                f"{identificador}|{nombre}|{categoria}|{creador}|{anio}\n"
            )

        estadisticas[identificador] = {
            "nombre": nombre,
            "poder": poder,
            "rareza": rareza
        }

        with open(ARCHIVO_BINARIO, "wb") as archivo:
            pickle.dump(estadisticas, archivo)

        print("\nPersonaje agregado correctamente.")

    except ValueError as error:
        print("Error de datos:", error)
    except FileNotFoundError:
        print("No se encontró uno de los archivos.")
    except (OSError, pickle.PickleError, EOFError) as error:
        print("Error al trabajar con archivos:", error)
    finally:
        print("Proceso de registro finalizado.\n")


def mostrar_coleccion():
    try:
        with open(ARCHIVO_TEXTO, "r", encoding="utf-8") as archivo:
            contenido = archivo.readlines()

        if not contenido:
            print("La colección está vacía.")
            return

        print("\n===== COLECCIÓN COMPLETA =====")
        for linea in contenido:
            datos = linea.strip().split("|")
            if len(datos) == 5:
                print(f"ID: {datos[0]}")
                print(f"Nombre: {datos[1]}")
                print(f"Videojuego: {datos[2]}")
                print(f"Creador: {datos[3]}")
                print(f"Año: {datos[4]}")
                print("------------------------------")

    except FileNotFoundError:
        print("El archivo de texto no existe.")
    except OSError as error:
        print("Error al leer el archivo:", error)


def buscar_personaje():
    try:
        nombre_buscar = input(
            "Escribe el nombre del personaje: "
        ).strip().lower()

        if not nombre_buscar:
            raise ValueError("El nombre no puede estar vacío.")

        encontrado = False
        with open(ARCHIVO_TEXTO, "r", encoding="utf-8") as archivo:
            for linea in archivo:
                datos = linea.strip().split("|")
                if len(datos) == 5 and datos[1].lower() == nombre_buscar:
                    print("\nPersonaje encontrado:")
                    print(f"ID: {datos[0]}")
                    print(f"Nombre: {datos[1]}")
                    print(f"Videojuego: {datos[2]}")
                    print(f"Creador: {datos[3]}")
                    print(f"Año: {datos[4]}")
                    encontrado = True

        if not encontrado:
            print("No se encontró el personaje.")

    except ValueError as error:
        print("Error:", error)
    except FileNotFoundError:
        print("No existe el archivo de colección.")
    except OSError as error:
        print("Error al buscar:", error)


def mostrar_estadisticas():
    try:
        with open(ARCHIVO_BINARIO, "rb") as archivo:
            estadisticas = pickle.load(archivo)

        if not estadisticas:
            print("No hay estadísticas registradas.")
            return

        print("\n===== ESTADÍSTICAS BINARIAS =====")
        for identificador, datos in estadisticas.items():
            print(f"ID: {identificador}")
            print(f"Nombre: {datos['nombre']}")
            print(f"Nivel de poder: {datos['poder']}")
            print(f"Rareza: {datos['rareza']}")
            print("------------------------------")

    except FileNotFoundError:
        print("El archivo binario no existe.")
    except (OSError, pickle.PickleError, EOFError) as error:
        print("Error al leer el archivo binario:", error)


def menu():
    crear_archivos()

    while True:
        print("===== MI COLECCIÓN DIGITAL 2.0 =====")
        print("1. Agregar personaje")
        print("2. Mostrar colección completa")
        print("3. Buscar personaje por nombre")
        print("4. Mostrar datos binarios")
        print("5. Salir")

        opcion = input("Selecciona una opción: ").strip()

        if opcion == "1":
            agregar_personaje()
        elif opcion == "2":
            mostrar_coleccion()
        elif opcion == "3":
            buscar_personaje()
        elif opcion == "4":
            mostrar_estadisticas()
        elif opcion == "5":
            print("Gracias por utilizar Mi Colección Digital.")
            break
        else:
            print("Opción inválida. Intenta nuevamente.\n")


if __name__ == "__main__":
    menu()
