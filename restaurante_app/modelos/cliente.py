"""
Módulo enfocado en la entidad Cliente.
Utiliza el enfoque de generación de constructores automáticos con dataclasses.
"""
from dataclasses import dataclass

@dataclass
class Cliente:
    """
    Maneja el registro de un comensal en Bite Me Restaurant.
    """
    nombre: str
    correo: str
    id_cliente: int

    def mostrar_informacion(self) -> str:
        """
        Retorna los detalles del cliente de forma estructurada.
        """
        return f"ID Cliente: {self.id_cliente} | Nombre: {self.nombre} | Contacto: {self.correo}"