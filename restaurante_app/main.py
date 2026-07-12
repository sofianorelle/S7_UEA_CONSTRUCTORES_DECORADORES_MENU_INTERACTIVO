"""
Punto de arranque del sistema interactivo para Bite Me Restaurant.
Coordina la interacción del menú con las funciones de captura del servicio.
"""
import sys
from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


def mostrar_menu():
    """Despliega el menú obligatorio de opciones en la consola."""
    print("\n========================================")
    print("        SISTEMA DE RESTAURANTE")
    print("========================================")
    print("1. Registrar producto")
    print("2. Listar productos")
    print("3. Buscar producto")
    print("----------------------------------------")
    print("4. Registrar cliente")
    print("5. Listar clientes")
    print("6. Buscar cliente")
    print("----------------------------------------")
    print("7. Salir")


def procesar_registro_producto(servicio: Restaurante):
    """Solicita los datos del plato coreano y crea el objeto Producto."""
    print("\n--- [Bite Me Restaurant] Registrar Producto Coreano ---")
    nombre = input("Nombre del platillo/bebida: ")
    categoria = input("Categoría (Ej: Kimchi, Ramen, K-BBQ): ")
    try:
        precio = float(input("Precio de venta ($): "))
        # Transforma el input en objeto mediante el constructor
        nuevo_prod = Producto(nombre, categoria, precio)
        servicio.registrar_producto(nuevo_prod)
        print("\n✅ El producto se guardó correctamente en el menú.")
    except ValueError as error_validación:
        print(f"\n❌ Error de ingreso: {error_validación}")


def procesar_listado_productos(servicio: Restaurante):
    """Muestra la información de los productos en el catálogo."""
    print("\n--- Menú Actual de Bite Me Restaurant ---")
    productos = servicio.listar_productos()
    if productos:
        for p in productos:
            print(p.mostrar_informacion())
    else:
        print("El menú se encuentra vacío actualmente.")


def procesar_busqueda_producto(servicio: Restaurante):
    """Busca un platillo específico por el nombre ingresado."""
    print("\n--- Búsqueda de Productos ---")
    nombre_busqueda = input("Ingrese el nombre del producto a buscar: ")
    encontrado = servicio.buscar_producto(nombre_busqueda)
    if encontrado:
        print(f"\n✨ Elemento localizado:\n{encontrado.mostrar_informacion()}")
    else:
        print("\n❌ No disponemos de ese producto en el catálogo.")


def procesar_registro_cliente(servicio: Restaurante):
    """Solicita datos e instancia un Cliente mediante dataclass."""
    print("\n--- Registrar Cliente de Convenio ---")
    nombre = input("Nombre completo del cliente: ")
    correo = input("Correo electrónico de contacto: ")
    try:
        id_cliente = int(input("Número de ID/Cédula único (Entero): "))
        nuevo_cli = Cliente(nombre, correo, id_cliente)
        servicio.registrar_cliente(nuevo_cli)
        print("\n✅ Cliente incorporado exitosamente al sistema.")
    except ValueError:
        print("\n❌ Error: El identificador ingresado debe ser un número entero.")


def procesar_listado_clientes(servicio: Restaurante):
    """Despliega la lista de todos los comensales registrados."""
    print("\n--- Registro de Clientes ---")
    clientes = servicio.listar_clientes()
    if clientes:
        for c in clientes:
            print(c.mostrar_informacion())
    else:
        print("No existen clientes cargados en el sistema actual.")


def procesar_busqueda_cliente(servicio: Restaurante):
    """Busca un cliente a partir de su identificador numérico."""
    print("\n--- Localización de Cliente ---")
    try:
        id_buscar = int(input("Ingrese el ID numérico del cliente: "))
        encontrado = servicio.buscar_cliente(id_buscar)
        if encontrado:
            print(f"\n✨ Ficha encontrada:\n{encontrado.mostrar_informacion()}")
        else:
            print("\n❌ El código ingresado no concuerda con ningún cliente.")
    except ValueError:
        print("\n❌ Error: Ingrese únicamente dígitos numéricos.")


def main():
    """Función de arranque principal."""
    # Instancia de la clase de servicio encargada de administrar las listas
    bite_me_app = Restaurante()

    while True:
        mostrar_menu()
        opcion = input("\nSeleccione una opción: ").strip()

        if opcion == "1":
            procesar_registro_producto(bite_me_app)
        elif opcion == "2":
            procesar_listado_productos(bite_me_app)
        elif opcion == "3":
            procesar_busqueda_producto(bite_me_app)
        elif opcion == "4":
            procesar_registro_cliente(bite_me_app)
        elif opcion == "5":
            procesar_listado_clientes(bite_me_app)
        elif opcion == "6":
            procesar_busqueda_cliente(bite_me_app)
        elif opcion == "7":
            print("\n⚙️ Cerrando el sistema de Bite Me Restaurant. ¡Buen provecho / 맛있게 드세요!")
            sys.exit()
        else:
            print("\n⚠️ Opción no válida. Intente un número del 1 al 7.")


if __name__ == "__main__":
    main()