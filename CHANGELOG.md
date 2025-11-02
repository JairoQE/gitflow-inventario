v1.0.0 – 2025-11-02
🚀 Added

Versión inicial del Sistema de Inventario, desarrollada en Flask con conexión a PostgreSQL.

Implementación de operaciones CRUD completas para productos:

Crear producto

Editar producto

Eliminar producto

Listar productos

Estructura del proyecto con Docker Compose (servicios web y db).

Configuración del entorno con .env para credenciales y variables.

Dependencias principales definidas en requirements.txt (Flask, SQLAlchemy, psycopg2-binary).

Inicio del flujo de trabajo GitFlow con ramas:

develop (desarrollo principal)

master (producción estable)

feature/add-product

feature/update-product

feature/delete-product

⚠️ Known Issues

Se permite ingresar valores negativos en el campo “stock”, lo que será corregido en un futuro hotfix.