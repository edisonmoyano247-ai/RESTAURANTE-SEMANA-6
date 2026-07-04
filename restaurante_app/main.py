from restaurante_app.modelos.platillo import Platillo
from restaurante_app.modelos.bebida import Bebida
from restaurante_app.servicios.restaurante import Restaurante


def mostrar_menu():
    """
    Muestra el menú principal del sistema.
    """

    print("\n========================================")
    print("      SISTEMA DE GESTIÓN DE RESTAURANTE")
    print("========================================")
    print("1. Registrar platillo")
    print("2. Registrar bebida")
    print("3. Mostrar productos en el menú")
    print("4. Salir")
    print("========================================")


def registrar_platillo(restaurante):
    """
    Solicita los datos de un platillo y lo registra.
    """

    print("\n=== REGISTRAR PLATILLO ===")

    nombre = input("Nombre del platillo: ")
    tipo = input("Tipo (Entrada / Fuerte / Postre): ")

    try:
        precio = float(input("Precio: "))

        platillo = Platillo(
            nombre,
            precio,
            tipo
        )

        restaurante.registrar_platillo(platillo)

    except ValueError:
        print("\nError: El precio debe ser un número válido.")


def registrar_bebida(restaurante):
    """
    Solicita los datos de un bebida y la registra.
    """

    print("\n=== REGISTRAR BEBIDA ===")

    nombre = input("Nombre de la bebida: ")
    tamano = input("Tamaño (Pequeño / Mediano / Grande): ")

    try:
        precio = float(input("Precio: "))

        bebida = Bebida(
            nombre,
            precio,
            tamano,
        )

        restaurante.registrar_bebida(bebida)

    except ValueError:
        print("\nError: El precio debe ser un número válido.")


def main():
    """
    Punto de entrada del sistema.
    """

    restaurante = Restaurante()

    while True:

        mostrar_menu()

        opcion = input("Seleccione una opción: ")

        if opcion == "1":

            registrar_platillo(restaurante)

        elif opcion == "2":

            registrar_bebida(restaurante)

        elif opcion == "3":

            restaurante.mostrar_productos()

        elif opcion == "4":

            print("\nGracias por utilizar el sistema.")
            break

        else:

            print("\nOpción no válida. Intente nuevamente.")


if __name__ == "__main__":
    main()