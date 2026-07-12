# 🍜 Bite Me Restaurant - Gestión Modular (Semana 7)

## 📖 Descripción

Este proyecto corresponde a la práctica de la **Semana 7** de la asignatura **Programación Orientada a Objetos (POO)**.

El sistema implementa una aplicación de consola para la gestión básica de **productos** y **clientes** de **Bite Me Restaurant**. Su propósito es aplicar el uso del constructor tradicional `__init__`, los decoradores `@property` y `@setter`, el decorador `@dataclass`, además de una arquitectura modular organizada por capas.

La aplicación permite registrar, listar y buscar productos y clientes mediante un menú interactivo, creando los objetos a partir de los datos ingresados por el usuario.

**Estudiante:** **Sofia Norelle Borja Heras**

---

# 🎯 Objetivos de aprendizaje

Durante el desarrollo del proyecto se aplican los siguientes conceptos:

- Implementar clases utilizando el constructor tradicional `__init__`.
- Comprender cómo Python crea e inicializa objetos.
- Aplicar el decorador `@dataclass` para simplificar la creación de clases orientadas a datos.
- Utilizar `@property` y `@setter` para controlar el acceso y modificación de atributos.
- Organizar el proyecto siguiendo una arquitectura modular por capas.
- Desarrollar una aplicación interactiva mediante un menú de consola.

---

# 📁 Estructura del proyecto

```text
restaurante_app/
│
├── modelos/
│   ├── __init__.py
│   ├── producto.py
│   └── cliente.py
│
├── servicios/
│   ├── __init__.py
│   └── restaurante.py
│
└── main.py
```

Cada carpeta cumple una responsabilidad específica:

- **modelos/** → Contiene las entidades principales del sistema (`Producto` y `Cliente`).
- **servicios/** → Contiene la lógica encargada de administrar los productos y clientes.
- **main.py** → Controla la interacción con el usuario mediante el menú de consola.

---

# 🏗 Constructor tradicional (`__init__`)

La clase **Producto** utiliza el constructor tradicional para inicializar sus atributos principales.

```python
producto = Producto(
    "Bibimbap",
    "Plato Principal",
    12.50
)
```

Cada vez que se crea un objeto `Producto`, el constructor recibe la información ingresada por el usuario y la asigna a sus atributos correspondientes, permitiendo que el objeto exista con datos válidos desde su creación.

---

# 🔒 Encapsulación con `@property`

La clase **Producto** implementa propiedades para controlar el acceso a sus atributos.

```python
@property
def nombre(self):
    return self._nombre
```

El decorador `@property` permite acceder a los atributos como si fueran variables normales, aunque internamente se ejecuten métodos que mantienen la encapsulación.

Ejemplo:

```python
print(producto.nombre)
```

---

# ✏ Modificación de atributos con `@setter`

Los métodos `@setter` permiten validar los datos antes de modificar un atributo.

Por ejemplo:

```python
@nombre.setter
def nombre(self, valor):
    if not valor.strip():
        raise ValueError("El nombre del producto no puede estar vacío.")
```

En este proyecto se validan los siguientes datos:

- El nombre del producto no puede estar vacío.
- La categoría no puede estar vacía.
- El precio debe ser mayor que cero.

Estas validaciones ayudan a mantener la información del sistema correcta y consistente.

---

# 🏷 Decorador `@dataclass`

La clase **Cliente** utiliza el decorador `@dataclass`.

Gracias a este decorador, Python genera automáticamente el constructor de la clase, reduciendo la cantidad de código necesaria.

```python
cliente = Cliente(
    "Sofía Borja",
    "sofiaborja@gmail.com",
    1600855322
)
```

Este enfoque resulta útil cuando una clase tiene como finalidad principal almacenar información.

---

# 📄 Método `mostrar_informacion()`

Las clases `Producto` y `Cliente` implementan el método `mostrar_informacion()`.

Este método devuelve una representación clara y ordenada de la información almacenada en cada objeto para mostrarla al usuario.

Ejemplo:

```python
print(producto.mostrar_informacion())
```

De esta manera, la lógica de presentación permanece organizada dentro de cada entidad.

---

# ⚙ Arquitectura por capas

El proyecto mantiene una estructura modular que separa las responsabilidades de cada componente.

## Modelos

Representan las entidades principales del sistema.

- Producto
- Cliente

## Servicios

La clase **Restaurante** administra la lógica del sistema.

Permite:

- Registrar productos.
- Listar productos.
- Buscar productos.
- Registrar clientes.
- Listar clientes.
- Buscar clientes.

## Programa principal

El archivo `main.py` coordina la interacción con el usuario mediante un menú de opciones y comunica las acciones con la clase de servicio.

---

# 📋 Menú interactivo

El sistema incorpora un menú que permite ejecutar las principales operaciones.

```text
========================================
        SISTEMA DE RESTAURANTE
========================================
1. Registrar producto
2. Listar productos
3. Buscar producto
----------------------------------------
4. Registrar cliente
5. Listar clientes
6. Buscar cliente
----------------------------------------
7. Salir
```

Cada opción del menú llama a una función específica encargada de solicitar la información al usuario, crear los objetos correspondientes y utilizar los métodos de la clase `Restaurante`.

---

# 🔄 Flujo del sistema

El funcionamiento general del programa sigue el siguiente proceso:

```text
Ingreso de datos mediante input()
              ↓
Constructor de la clase correspondiente
              ↓
Creación del objeto
              ↓
Registro en la clase Restaurante
              ↓
Listado o búsqueda de la información
```

Este flujo permite transformar la información ingresada por el usuario en objetos que posteriormente son almacenados y administrados por el sistema.

---

# 💡 Buenas prácticas aplicadas

Durante el desarrollo del proyecto se implementaron las siguientes buenas prácticas:

- Organización del código mediante paquetes.
- Separación de responsabilidades entre modelos, servicios y programa principal.
- Uso de nombres descriptivos para clases, métodos y variables.
- Documentación mediante docstrings.
- Encapsulación utilizando `@property` y `@setter`.
- Uso de `@dataclass` para clases orientadas al almacenamiento de datos.
- Métodos con una única responsabilidad.
- Creación dinámica de objetos a partir de datos ingresados por el usuario.

---

# 🆕 Conceptos aprendidos

Al desarrollar este proyecto se fortalecieron los siguientes conocimientos:

- Constructor tradicional (`__init__`).
- Decorador `@dataclass`.
- Decoradores `@property` y `@setter`.
- Encapsulación de atributos.
- Validación de datos.
- Arquitectura modular por capas.
- Desarrollo de aplicaciones de consola mediante funciones y menús interactivos.
- Creación dinámica de objetos utilizando `input()`.

---

# 📌 Conclusión

El desarrollo de este proyecto permitió comprender cómo los datos ingresados por el usuario pueden convertirse en objetos mediante constructores y ser administrados por una clase de servicio dentro de una arquitectura modular.

Además, el uso del constructor `__init__`, los decoradores `@property`, `@setter` y `@dataclass` facilita la creación de aplicaciones orientadas a objetos más organizadas, seguras y fáciles de mantener, aplicando buenas prácticas de programación en Python.