class Producto:
    """Representa un producto general del sistema de restaurante.

    Esta clase actúa como clase padre para demostrar el concepto
    de herencia en Programación Orientada a Objetos.
    """

    def __init__(self, nombre, precio):
        """Inicializa un nuevo producto.

        Args:
            nombre (str): Nombre del producto.
            precio (float): Precio de venta del producto.
        """
        self.nombre = nombre
        # Inicializamos el atributo privado vacío
        self.__precio = 0.0
        # Usamos el método de validación para asegurar que el precio inicial sea correcto
        self.cambiar_precio(precio)

    def obtener_precio(self):
        """Devuelve el precio del producto.

        Returns:
            float: Precio del producto.
        """
        return self.__precio

    def cambiar_precio(self, nuevo_precio):
        """Actualiza el precio del producto.

        Valida que el precio no sea negativo ni igual a cero al momento de modificarlo.

        Args:
            nuevo_precio (float): Nuevo precio asignado.
        """
        if nuevo_precio > 0:
            self.__precio = nuevo_precio
        else:
            print("\nError: El precio debe ser un número mayor a cero.")

    def mostrar_informacion(self):
        """Muestra la información del producto.
        
        Este método será sobrescrito por las clases hijas para demostrar polimorfismo.
        """
        print("\n=== PRODUCTO ===")
        print(f"Producto : {self.nombre}")
        print(f"Precio   : ${self.__precio:.2f}")