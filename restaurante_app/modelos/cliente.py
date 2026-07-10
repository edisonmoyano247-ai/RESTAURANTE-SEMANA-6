from dataclasses import dataclass


@dataclass
class Cliente:
    
    nombre: str
    correo: str
    identificador: int

    def mostrar_informacion(self) -> str:
        
        return (
            f"Nombre: {self.nombre} | "
            f"Correo: {self.correo} | "
            f"ID: {self.identificador}"
            
        )