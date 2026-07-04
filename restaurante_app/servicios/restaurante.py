from restaurante_app.modelos.platillo import Platillo
from restaurante_app.modelos.bebida import Bebida

class Restaurante:
    """
    Gestiona los productos del menú del sistema.

    Esta clase pertenece a la capa de servicios y se encarga de
    administrar la información almacenada en el restaurante.
    """

    def __init__(self):
        """
        Inicializa la lista de productos del menú.
        """
        self.productos = []
        
        # Aqui le agrego los dos platillos
        p1 = Platillo("Seco de Pollo", 4.50, "Fuerte")
        p2 = Platillo("Ceviche de Camarón", 8.00, "Fuerte")
        self.registrar_platillo(p1)
        self.registrar_platillo(p2)

        b1 = Bebida("Chicha de Jora", 1.50, "Grande")
        b2 = Bebida("Limonada Imperial", 2.00, "Mediano")
        self.registrar_bebida(b1)
        self.registrar_bebida(b2)

    def registrar_platillo(self, platillo):
        """
        Registra un nuevo platillo en el menú.

        Args:
            platillo (Platillo): Objeto de tipo Platillo.
        """
        self.productos.append(platillo)
        print("\nPlatillo registrado correctamente.")

    def registrar_bebida(self, bebida):
        """
        Registra una nueva bebida en el menú.

        Args:
            bebida (Bebida): Objeto de tipo Bebida.
        """
        self.productos.append(bebida)
        print("\nBebida registrado correctamente.")

    def mostrar_productos(self):
        """
        Muestra todos los productos registrados en el menú.
        """
        print("\n========= PRODUCTOS =========")

        if not self.productos:
            print("No existen productos registrados.")
            return

        print("\nDemostración del polimorfismo:\n")
        for producto in self.productos:
            producto.mostrar_informacion()