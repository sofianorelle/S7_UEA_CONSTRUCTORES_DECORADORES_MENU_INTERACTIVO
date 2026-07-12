"""
Módulo de servicios. Administra las operaciones de almacenamiento y consulta
sobre las colecciones de Bite Me Restaurant.
"""
from modelos.producto import Producto
from modelos.cliente import Cliente

class Restaurante:
    """
    Controlador centralizado para administrar el catálogo de platillos y clientes.
    """
    def __init__(self):
        self.productos = []
        self.clientes = []

    # --- Gestión del Catálogo de Productos ---
    def registrar_producto(self, nuevo_producto: Producto):
        """Agrega un objeto Producto a la lista."""
        self.productos.append(nuevo_producto)

    def listar_productos(self):
        """Retorna la lista completa de productos."""
        return self.productos

    def buscar_producto(self, nombre_producto: str):
        """Busca un producto por su nombre ignorando mayúsculas."""
        for prod in self.productos:
            if prod.nombre.lower() == nombre_producto.strip().lower():
                return prod
        return None

    # --- Gestión del Registro de Clientes ---
    def registrar_cliente(self, nuevo_cliente: Cliente):
        """Agrega un objeto Cliente a la lista."""
        self.clientes.append(nuevo_cliente)

    def listar_clientes(self):
        """Retorna la lista completa de clientes."""
        return self.clientes

    def buscar_cliente(self, id_buscado: int):
        """Busca un cliente por su ID numérico entero."""
        for cli in self.clientes:
            if cli.id_cliente == id_buscado:
                return cli
        return None