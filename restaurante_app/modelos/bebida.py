from restaurante_app.modelos.producto import Producto


class Bebida(Producto):
    """
    Representa una bebida dentro del sistema de restaurante.

    Hereda los atributos y métodos de la clase Producto para demostrar
    el concepto de herencia y polimorfismo.
    """

    def __init__(self, nombre, precio, tamano):
        """
        Inicializa una nueva bebida.

        Args:
            nombre (str): Nombre de la bebida.
            precio (float): Precio de venta de la bebida.
            tamano (str): Tamaño de la bebida (ej. Pequeño, Mediano, Grande).
        """
        # Enviamos el nombre y el precio a la clase padre Producto
        super().__init__(nombre, precio)
        self.tamano = tamano

    def mostrar_informacion(self):
        """
        Muestra la información de la bebida.
        
        Sobrescribe el método de la clase Producto para aplicar polimorfismo.
        """
        print("\n=== BEBIDA ===")
        print(f"Nombre : {self.nombre}")
        print(f"Precio : ${self.obtener_precio():.2f}")
        print(f"Tamaño : {self.tamano}")