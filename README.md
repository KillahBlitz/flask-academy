# Flask Academy 🎓

![Flask](https://img.shields.io/badge/Flask-3.0.0-green)
![Python](https://img.shields.io/badge/Python-3.12-blue)
![MySQL](https://img.shields.io/badge/MySQL-8.0-orange)
![Bootstrap](https://img.shields.io/badge/Bootstrap-5.3.0-purple)

Sistema de gestión de cursos desarrollado con Flask, MySQL y Bootstrap 5. Aplicación web completa con operaciones CRUD (Crear, Leer, Actualizar, Eliminar) para administrar cursos académicos.

## 📋 Características

- ✅ **CRUD Completo** - Crear, leer, actualizar y eliminar cursos
- ✅ **Interfaz Moderna** - Diseño responsivo con Bootstrap 5 y tema oscuro
- ✅ **Base de Datos MySQL** - Persistencia de datos con SQLAlchemy
- ✅ **Migraciones** - Control de versiones de base de datos con Flask-Migrate
- ✅ **Formularios Validados** - Validación con Flask-WTF
- ✅ **Vista Previa en Tiempo Real** - JavaScript para previsualizar cambios
- ✅ **Confirmación de Eliminación** - Protección contra eliminaciones accidentales

## 🛠️ Tecnologías Utilizadas

### Backend
- **Flask 3.0.0** - Framework web de Python
- **SQLAlchemy** - ORM para base de datos
- **Flask-Migrate** - Migraciones de base de datos
- **Flask-WTF** - Formularios y validación
- **PyMySQL** - Conector MySQL para Python
- **python-dotenv** - Gestión de variables de entorno

### Frontend
- **Bootstrap 5.3.0** - Framework CSS
- **Bootstrap Icons** - Iconografía
- **JavaScript** - Interactividad del lado del cliente

### Base de Datos
- **MySQL 8.0** - Sistema de gestión de base de datos

## 📁 Estructura del Proyecto

```
Backend/
├── app.py                 # Aplicación principal
├── models.py             # Modelos de SQLAlchemy
├── forms.py              # Formularios Flask-WTF
├── extensions.py         # Extensiones de Flask
├── .env                  # Variables de entorno
├── requirements.txt      # Dependencias Python
├── services/
│   └── courses_services.py  # Lógica de negocio
├── templates/
│   ├── index.html        # Página principal
│   ├── add_course.html   # Formulario agregar curso
│   └── edit_course.html  # Formulario editar curso
└── migrations/           # Migraciones de base de datos
```

## 🚀 Instalación

### 1. Clonar el repositorio

```bash
cd Backend
```

### 2. Crear entorno virtual

```bash
python -m venv .venv
source .venv/bin/activate  # En Windows: .venv\Scripts\activate
```

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 4. Configurar variables de entorno

Crea un archivo `.env` en la raíz del proyecto:

```env
SECRET_KEY=tu_clave_secreta_aqui
DB_USER=root
DB_PASSWORD=tu_contraseña_mysql
DB_HOST=localhost
DB_PORT=3306
DB_NAME=flask_acacdemy_db
```

### 5. Configurar base de datos

Ver [DATABASE_SETUP.md](DATABASE_SETUP.md) para instrucciones detalladas.

### 6. Ejecutar migraciones

```bash
flask db upgrade
```

### 7. Ejecutar la aplicación

```bash
python app.py
```

La aplicación estará disponible en `http://localhost:5000`

## 📊 Modelo de Datos

### Tabla: `course`

| Campo       | Tipo          | Descripción                    |
|-------------|---------------|--------------------------------|
| id_course   | INT (PK)      | ID único del curso             |
| name        | VARCHAR(100)  | Nombre del curso               |
| instructor  | VARCHAR(100)  | Nombre del instructor          |
| duration    | DECIMAL(10,2) | Duración en horas              |
| created_at  | DATETIME      | Fecha de creación              |
| updated_at  | DATETIME      | Fecha de última actualización  |

## 🔧 Comandos Útiles

### Flask-Migrate

```bash
# Inicializar migraciones (solo primera vez)
flask db init

# Crear nueva migración
flask db migrate -m "descripción"

# Aplicar migraciones
flask db upgrade

# Revertir migración
flask db downgrade

# Ver historial
flask db history
```

### MySQL

```bash
# Conectarse a MySQL
mysql -u root -p

# Seleccionar base de datos
USE flask_acacdemy_db;

# Ver tablas
SHOW TABLES;

# Ver estructura de tabla
DESCRIBE course;

# Ver registros
SELECT * FROM course;
```

## 📸 Capturas de Pantalla

### Página Principal
- Dashboard con estadísticas
- Tabla de cursos con acciones (Ver, Editar, Eliminar)
- Información del sistema

### Agregar Curso
- Formulario con validación
- Vista previa en tiempo real
- Consejos para crear buenos cursos

### Editar Curso
- Formulario prellenado con datos actuales
- Vista previa dinámica
- Información del registro (ID, fechas)

## 🎯 Funcionalidades

### Crear Curso
1. Clic en "Nuevo Curso"
2. Llenar formulario (Nombre, Instructor, Duración)
3. Ver vista previa en tiempo real
4. Guardar curso

### Editar Curso
1. Clic en botón de editar (lápiz amarillo)
2. Modificar campos deseados
3. Ver cambios en vista previa
4. Guardar o restaurar valores originales

### Eliminar Curso
1. Clic en botón de eliminar (basura roja)
2. Confirmar eliminación
3. Curso eliminado de la base de datos

## 🔐 Seguridad

- ✅ Protección CSRF en formularios
- ✅ Validación de datos en backend
- ✅ Variables de entorno para credenciales
- ✅ Confirmación antes de eliminar

## 📝 Próximas Funcionalidades

- [ ] Sistema de autenticación de usuarios
- [ ] API RESTful completa
- [ ] Paginación de cursos
- [ ] Búsqueda y filtros
- [ ] Gestión de estudiantes
- [ ] Dashboard con gráficas
- [ ] Exportación a PDF/Excel
- [ ] Upload de imágenes para cursos

## 🤝 Contribuciones

Las contribuciones son bienvenidas. Por favor:

1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

## 📄 Licencia

Este proyecto es de código abierto y está disponible bajo la licencia MIT.

## 👨‍💻 Autor

**KillahBlitz**

---

⭐ Si te gusta este proyecto, dale una estrella en GitHub!

**Desarrollado con ❤️ usando Flask y Bootstrap 5**