Creación de un sistema de gestión de restaurante, integrando principios fundamentales de la POO: herencia, encapsulación y polimorfismo. 

Estudiante: Moyano Teca Edison Humberto
Asignatura: Programación Orientada a Objetos 
Tarea: Semana 6


Descripción del Proyecto
Este proyecto consiste  desarrollar una  sistema mejorado de un restaurante, aplicando principios fundamentales de la POO: herencia, encapsulación y polimorfismo, en doce se construyó jjerarquías de clases basada en productos del restaurante, donde una clase padre Producto permitió crear clases hijas más específicas como Platillo y Bebida, para lo cual se procedió además a crear dentro de la clase restaurante 02 platos y 02 bebidas. 

## Estructura del Proyecto
El repositorio está organizado de forma modular de acuerdo con la siguiente estructura de carpetas y archivos, es importante indicar que se utilizaron principios fundamentales de la POO como son: herencia, encapsulación y polimorfismo.

```text
restaurante_app/
│
├── modelos/
│   ├── __init__.py
│   ├── producto.py
│   ├── platillo.py
│   └── bebida.py
├── servicios/
│   ├── __init__.py
│   └── restaurante.py
├── main.py
