# 🧩 Proyecto Django: Gestor de Tareas

## 📘 Descripción general
Aplicación web desarrollada con **Django 5.2.7** que permite gestionar tareas personales con autenticación de usuarios y roles.  
Incluye registro, inicio/cierre de sesión y sistema de permisos mediante grupos:  
- **Usuarios normales:** solo pueden ver, crear y eliminar sus propias tareas.  
- **Gestores:** pueden ver y eliminar todas las tareas.

---

## ⚙️ Tecnologías utilizadas
- Python 3.13  
- Django 5.2.7  
- SQLite3 (por defecto)  
- HTML + Bootstrap 5  

---

## 🚀 Instalación y ejecución

### 1️⃣ Clonar el proyecto
```bash
git clone https://github.com/tuusuario/GestorTareas.git
cd GestorTareas
```

### 2️⃣ Crear y activar entorno virtual
```bash
python -m venv venv
source venv/Scripts/activate   # En Windows
# o
source venv/bin/activate       # En Linux/Mac
```

### 3️⃣ Instalar dependencias
```bash
pip install django
```

### 4️⃣ Aplicar migraciones
```bash
python manage.py makemigrations
python manage.py migrate
```

### 5️⃣ Crear superusuario (opcional)
```bash
python manage.py createsuperuser
```

### 6️⃣ Ejecutar el servidor
```bash
python manage.py runserver
```
Luego abre: 👉 http://127.0.0.1:8000/

---

## 🧱 Estructura del proyecto

```
gestor_tareas/
│
├── gestor_tareas/
│   ├── settings.py
│   ├── urls.py
│
├── tareas/
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   ├── templates/tareas/
│   │   ├── lista.html
│   │   ├── detalle.html
│   │   ├── agregar.html
│   │   ├── eliminar.html
│   │   ├── login.html
│   │   ├── registro.html
│
├── db.sqlite3
└── manage.py
```

---

## 👥 Roles y permisos

### 👤 Usuario normal
- Puede agregar, ver y eliminar **solo sus propias tareas**.

### 🧑‍💼 Gestor
- Puede ver y eliminar **todas las tareas** del sistema.

Los roles se gestionan desde el panel de administración:
```
http://127.0.0.1:8000/admin/
```

1. Crear grupo “Gestores”  
2. Asignar usuarios al grupo según corresponda

---

## 🧾 Modelos principales

```python
class Tarea(models.Model):
    usuario = models.ForeignKey(User, on_delete=models.CASCADE)
    titulo = models.CharField(max_length=100)
    descripcion = models.TextField()
    fecha_creacion = models.DateTimeField(auto_now_add=True)
```

---

## 🖼️ Capturas recomendadas
1. Registro de usuario  
2. Inicio de sesión  
3. Lista de tareas vacía y con tareas  
4. Eliminar tarea (confirmación)
5. Vista desde gestor mostrando usuario creador

---

## 📄 Conclusiones
Este proyecto permitió aplicar los siguientes conceptos:
- Autenticación con `UserCreationForm` y `AuthenticationForm`
- Decoradores `@login_required`
- Uso de `ModelForm` para crear y editar registros
- Roles mediante grupos (`auth.Group`)
- Plantillas dinámicas con Bootstrap

---

## 🧠 Próximas mejoras
- Edición de tareas  
- Recuperación de contraseña  
- Asignar tareas entre usuarios  
- Paginación y búsqueda  
