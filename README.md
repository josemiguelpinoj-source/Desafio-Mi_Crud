# Desafio Mi_Crud

Aplicación de ejemplo de **CRUD (Crear, Leer, Actualizar, Eliminar)** desarrollada con **Django**.

## Descripción

Esta aplicación permite gestionar registros a través de un panel web completo. Incluye dos modelos principales:

- **Dato**: registro con un `nombre` y un `valor` (entidad principal del CRUD).
- **Producto**: registro con `nombre`, `precio` y `stock`.

La lógica del CRUD se implementa en el controlador `miapp`, usando las operaciones:

- **R · Leer**: lista todos los datos y productos (`miapp.views.lista`).
- **C · Crear**: muestra el formulario y guarda un dato nuevo (`miapp.views.crear`).
- **U · Actualizar**: muestra el formulario con el dato y guarda los cambios (`miapp.views.editar`).
- **D · Eliminar**: pide confirmación y borra el dato (`miapp.views.eliminar`).

## Estructura del proyecto

```
mi_crud/
├── manage.py
├── requirements.txt
├── datos.json
├── db.sqlite3
├── config/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
└── miapp/
    ├── models.py
    ├── views.py
    ├── urls.py
    ├── admin.py
    ├── apps.py
    ├── tests.py
    ├── migrations/
    ├── static/
    │   └── miapp/
    │       └── estilos.css
    └── templates/
        └── miapp/
            ├── base.html
            ├── lista.html
            ├── crear.html
            ├── editar.html
            └── eliminar.html
```

## Tecnologías utilizadas

- [Python](https://www.python.org/)
- [Django](https://www.djangoproject.com/) 5.2
- [django-tidb](https://github.com/tidb-platform/django-tidb) (conexión a [TiDB](https://www.pingcap.com/))

## Cómo ejecutar el proyecto

1. Clonar el repositorio:

   ```bash
   git clone https://github.com/josemiguelpinoj-source/Desafio-Mi_Crud.git
   ```

2. Crear y activar el entorno virtual:

   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```

3. Instalar las dependencias:

   ```bash
   pip install -r requirements.txt
   ```

4. Aplicar las migraciones y ejecutar el servidor:

   ```bash
   python manage.py migrate
   python manage.py runserver
   ```

5. Levantar el panel en: <http://127.0.0.1:8000/>

## Acceso al administrador

El CRUD de productos se gestiona desde el panel de administración de Django:

```bash
python manage.py createsuperuser
python manage.py runserver
```

Luego ingresa en: <http://127.0.0.1:8000/admin/>

## Endpoints principales

| Método | Ruta                     | Descripción                          |
| ------ | ------------------------ | ------------------------------------ |
| GET    | `/`                      | Lista datos y productos             |
| GET    | `/crear/`                | Muestra el formulario de creación  |
| GET    | `/editar/<id>/`          | Muestra el formulario de edición   |
| POST   | `/editar/<id>/`          | Guarda los cambios del dato        |
| GET    | `/eliminar/<id>/`        | Muestra la confirmación de borrado |
| POST   | `/eliminar/<id>/`        | Elimina el dato                    |

## Licencia

Este proyecto es de uso personal / educativo.
