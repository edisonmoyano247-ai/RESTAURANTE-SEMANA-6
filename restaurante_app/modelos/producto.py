class Producto:
  
    def __init__(self, nombre: str, categoria: str, precio: int, disponible: bool = True):
        
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio
        self.disponible = disponible
     

    @property
    def nombre(self) -> str:
        return self._nombre
    
    @nombre.setter
    def nombre(self, nuevo_nombre: str):
        if not nuevo_nombre.strip():
            raise ValueError("El título no puede estar vacío.")

        self._nombre = nuevo_nombre


    @property
    def categoria(self) -> str:
        return self._categoria
        
    @nombre.setter
    def categoria(self, nuevo_categoria: str):
        if not nuevo_categoria.strip():
            raise ValueError("El título no puede estar vacío.")

        self._categoria = nuevo_categoria

    @property
    def precio(self) -> int:
            return self._precio
        
    @nombre.setter
    def precio(self, nuevo_precio: int):
        if not nuevo_precio.strip():
                raise ValueError("El título no puede estar vacío.")

        self._precio = nuevo_precio

    @property
    def disponible(self) -> bool:
        return self._disponible

    @disponible.setter
    def disponible(self, estado: bool):
        self._disponible = estado

    def mostrar_informacion(self) -> str:
        estado = "Disponible" if self.disponible else "Prestado"

        return (
            f"Nombre: {self._nombre} | "
            f"Categoria: {self.categoria} | "
            f"Precio: {self.precio} | "
            f"Estado: {estado}"
        )