# Guía de Instalación, Ejecución y Bitácora Técnica — Villa 360 (Django)

## 1. Preparación del entorno virtual en Windows (PowerShell / CMD / VS Code)
```powershell
cd villa360_django_project
python -m venv venv
.env\Scriptsctivate
pip install -r requirements.txt
```

## 2. Migraciones, carga inicial de datos y ejecución del servidor
```powershell
python manage.py makemigrations
python manage.py migrate
python manage.py cargar_lugares_villa360
python manage.py runserver
```

Abre en tu navegador:
- Inicio: `http://127.0.0.1:8000/`
- Buscador y catálogo de lugares: `http://127.0.0.1:8000/lugares/`
- Nuevo lugar (CRUD): `http://127.0.0.1:8000/lugares/nuevo/`
- Contacto: `http://127.0.0.1:8000/contacto/`
- Panel de administración: `http://127.0.0.1:8000/admin/`

## 3. Control de versiones con Git y GitHub
```powershell
git init
git add .
git commit -m "feat: estructura inicial y funcionalidades de Villa 360 en Django"
git branch -M main
git remote add origin https://github.com/TU_USUARIO/villa360-django.git
git push -u origin main
```

## 4. Casos de prueba rápidos para evidencia
1. **Contenido dinámico y condicionales (`inicio.html`)**: Verifica el título `"Bienvenidos a Villa 360 - Villa Victoria"`, el mensaje `"Conoce nuestra comunidad"` y el bloque condicional `mostrar_mensaje`.
2. **Ciclo de lugares (`{% for lugar in lugares %}`)**: Verifica que se muestren los 5 lugares iniciales (o los registros almacenados en BD/ORM) y que al no existir registros se muestre `"Actualmente no existen lugares registrados."`.
3. **Buscador y categorías (`/lugares/`)**: Prueba buscar palabras como `"plaza"`, `"mercado"` o `"deportiva"` y filtrar por categoría.
4. **Formulario de contacto (`/contacto/`)**: Envía el formulario vacío o con datos inválidos para comprobar mensajes de error claros y envíalo con datos válidos para verificar el mensaje de éxito.
5. **Operaciones CRUD**: Crea, edita y elimina un registro de `Lugar` y revisa la persistencia en SQLite/Admin.
