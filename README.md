# Portafolio Django — Nicolás & Oscar

Proyecto base en **Django** para un portafolio de dos estudiantes.

## Requisitos
- Python 3.10+
- Pip

## Instalación rápida

```bash
cd portafolio_django
python -m venv .venv
source .venv/bin/activate  # En Windows: .venv\Scripts\activate
pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py loaddata fixtures.json  # o: python manage.py load_demo
python manage.py runserver
```

Abre: http://127.0.0.1:8000/

## Estructura
- `portafolio_site/` proyecto Django (settings/urls/wsgi/asgi)
- `portafolio/` app con modelos `Student` y `Project`
- `templates/` plantillas base, inicio, detalle de estudiante y proyecto
- `static/` CSS sencillo listo para producción (modo DEBUG)

## Datos de ejemplo
Incluye a **Nicolás** y **Oscar** y dos proyectos de muestra. Puedes editar el archivo `fixtures.json`.

## Comandos útiles
```bash
python manage.py createsuperuser
python manage.py test
python manage.py load_demo  # crea migraciones, migra y carga fixtures automáticamente
```

## Deploy
- Configura `SECRET_KEY` y `DEBUG=False`
- Ajusta `ALLOWED_HOSTS`
- Usa `collectstatic` para servir archivos estáticos en producción
