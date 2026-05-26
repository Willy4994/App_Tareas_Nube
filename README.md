# Aplicación de Tareas en la Nube

Esta es una aplicación personalizada con arquitectura por capas.

## Capas del sistema

1. Capa de presentación:
   - HTML, CSS y formularios web.
   - Permite al usuario crear, ver, completar y eliminar tareas.

2. Capa de lógica:
   - Backend desarrollado con Python Flask.
   - Procesa las solicitudes del usuario y controla las rutas del sistema.

3. Capa de datos:
   - Base de datos SQLite local.
   - En la nube puede conectarse a PostgreSQL usando DATABASE_URL.

## Cómo ejecutar localmente

```bash
pip install -r requirements.txt
python app.py
```

Luego abrir:

```text
http://127.0.0.1:5000
```

## Endpoints principales

| Ruta | Método | Descripción |
|---|---|---|
| / | GET | Muestra todas las tareas |
| /crear | POST | Crea una tarea |
| /completar/id | GET | Cambia el estado de una tarea |
| /eliminar/id | GET | Elimina una tarea |
| /api/tareas | GET | Devuelve las tareas en formato JSON |

## Despliegue en la nube

Puede subirse a plataformas como Render, Railway o PythonAnywhere.