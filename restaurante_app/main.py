from restaurante_app.modelos.producto import Producto
from restaurante_app.modelos.cliente import Cliente
from restaurante_app.servicios.restaurante import Restaurante


def mostrar_menu():
    """
    Muestra el menú principal del sistema.
    """

    print("\n========================================")
    print("      SISTEMA DE GESTIÓN DE RESTAURANTE")
    print("========================================")
    print("1. Registrar producto")
    print("2. Listar productos")
    print("3. Buscar producto")
    print("________________________________________")
    print("4. Registrar cliente")
    print("5. Listar clientes")
    print("6. Buscar cliente")
    print("========================================")
    print("7. Salir")

def registrar_producto(restaurante):
    
    print("\n--- Registrar producto ---")

    nombre = input("Nombre: ")
    categoria = input("Categoria: ")
    precio = input("Precio: ")

    producto = Producto(nombre, categoria, precio)

    restaurante.agregar_producto(producto)

    print("\nproducto registrado correctamente.")


def listar_productos(restaurante):
    
    print("\n--- Lista de productos ---")

    productos = restaurante.listar_productos()

    if productos:

        for producto in productos:
            print(producto.mostrar_informacion())

    else:
        print("No existen libros registrados.")


def buscar_producto(restaurante):
    
    print("\n--- Buscar producto ---")

    nombre = input("Ingrese el nombre del producto: ")

    producto = restaurante.buscar_producto(nombre)

    if producto:
        print("\nProducto encontrado:")
        print(producto.mostrar_informacion())
    else:
        print("\nNo se encontró el producto.")


def registrar_cliente(restaurante):
    
    print("\n--- Registrar cliente ---")

    nombre = input("Nombre: ")
    correo = input("Correo electrónico: ")
    identificador = int(input("Identificador del cliente: "))

    cliente = Cliente(nombre, correo, identificador)

    restaurante.agregar_cliente(cliente)

    print("\nCliente registrado correctamente.")


def listar_clientes(restaurante):
  
    print("\n--- Lista de clientess ---")

    clientes = restaurante.listar_clientes()

    if clientes:

        for cliente in clientes:
            print(cliente.mostrar_informacion())

    else:
        print("No existen clientes registrados.")


def buscar_cliente(restaurante):

    print("\n--- Buscar cliente ---")

    identificador = int(input("Ingrese el Identificador del cliente: "))

    clienet = restaurante.buscar_cliente(identificador)

    if Cliente:
        print("\nCliente encontrado:")
        print(Cliente.mostrar_informacion())
    else:
        print("\nNo se encontró el cliente.")


def main():
    """
    Ejecuta el sistema Restaurante.
    """

    restaurante = Restaurante()

    while True:

        mostrar_menu()

        opcion = input("\nSeleccione una opción: ")

        if opcion == "1":
            registrar_producto(restaurante)

        elif opcion == "2":
            listar_productos(restaurante)

        elif opcion == "3":
            buscar_producto(restaurante)

        elif opcion == "4":
            registrar_cliente(restaurante)

        elif opcion == "5":
            listar_clientes(restaurante)

        elif opcion == "6":
            buscar_cliente(restaurante)

        elif opcion == "7":
            print("\nGracias por utilizar el sistema Restaurante.")
            break

        else:
            print("\nOpción no válida. Intente nuevamente.")


if __name__ == "__main__":
    main()