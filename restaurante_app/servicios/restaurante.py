from restaurante_app.modelos.producto import Producto
from restaurante_app.modelos.cliente import Cliente

class Restaurante:
   
    def __init__(self):
        
        self.productos = []
        self.clientes = []
        
    # ==================================================
    #   Métodos para gestionar Productos
    # ==================================================
    def agregar_producto(self, producto: Producto):
        """
        Agrega un libro al restaurante.
        """

        self.productos.append(producto)

    def listar_productos(self):
        """
        Devuelve la lista de productos registrados.
        """

        return self.productos

    def buscar_producto(self, nombre: str):
        """
        Busca un libro por su nombre.
        """

        for producto in self.productoss:

            if producto.nombre.lower() == nombre.lower():
                return producto

        return None

    # ==================================================
    # Métodos para gestionar clientes
    # ==================================================

    def agregar_cliente(self, cliente: Cliente):
        """
        Agrega un cliente al restaurante.
        """

        self.clientes.append(cliente)

    def listar_clientes(self):
        """
        Devuelve la lista de clientes registrados.
        """

        return self.clientes

    def buscar_cliente(self, identificador: int):
        """
        Busca un usuario por su identificador.
        """

        for cliente in self.clientes:

            if cliente.identificador == identificador:
                return cliente

        return None