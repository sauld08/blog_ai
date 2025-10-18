# Proyecto Django: Blog de Noticias

Instrucciones básicas:

1. Crear entorno virtual:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

2. Migraciones y superusuario:

```powershell
python manage.py migrate
python manage.py createsuperuser
```

3. Correr servidor:

```powershell
python manage.py runserver
```

Media: las imágenes subidas se guardan en la carpeta `media/`.

Notas adicionales:

- Crear la app y migraciones (si no existen):

```powershell
python manage.py makemigrations
python manage.py migrate
```

- Crear superusuario para acceder al admin:

```powershell
python manage.py createsuperuser
```

- Para servir archivos media en desarrollo, `mi_site/urls.py` ya está configurado cuando DEBUG=True.

