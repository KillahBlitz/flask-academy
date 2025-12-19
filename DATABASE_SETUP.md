# Configuración de Base de Datos MySQL 🗄️

Guía paso a paso para configurar MySQL y crear la base de datos para Flask Academy.

## 📋 Requisitos Previos

- MySQL 8.0 o superior instalado
- Acceso con permisos de administrador (root)

## 🔧 Instalación de MySQL

### macOS

```bash
# Usando Homebrew
brew install mysql

# Iniciar MySQL
brew services start mysql

# Verificar que está corriendo
brew services list | grep mysql
```

### Windows

1. Descargar MySQL desde [https://dev.mysql.com/downloads/installer/](https://dev.mysql.com/downloads/installer/)
2. Ejecutar el instalador
3. Configurar contraseña para usuario root
4. Iniciar MySQL Server

### Linux (Ubuntu/Debian)

```bash
# Actualizar repositorios
sudo apt update

# Instalar MySQL
sudo apt install mysql-server

# Verificar servicio
sudo systemctl status mysql
```

## 🚀 Configuración Inicial

### 1. Conectarse a MySQL

```bash
# Sin contraseña (primera vez)
mysql -u root

# Con contraseña
mysql -u root -p
```

### 2. Configurar Contraseña (si es necesario)

```sql
-- Dentro de MySQL
ALTER USER 'root'@'localhost' IDENTIFIED BY 'tu_contraseña_segura';
FLUSH PRIVILEGES;
```

## 📊 Crear Base de Datos y Tabla

### Opción 1: Usando Flask-Migrate (Recomendado)

Esta es la forma recomendada ya que gestiona automáticamente las migraciones.

#### 1. Crear solo la base de datos

```sql
-- Conectarse a MySQL
mysql -u root -p

-- Crear la base de datos
CREATE DATABASE flask_acacdemy_db;

-- Verificar que se creó
SHOW DATABASES;

-- Salir
exit;
```

#### 2. Configurar archivo .env

```env
SECRET_KEY=super-clave-ultra-secreta-para-desarrollo
DB_USER=root
DB_PASSWORD=tu_contraseña_mysql
DB_HOST=localhost
DB_PORT=3306
DB_NAME=flask_acacdemy_db
```

#### 3. Ejecutar migraciones de Flask

```bash
# Activar entorno virtual
source .venv/bin/activate  # Windows: .venv\Scripts\activate

# Aplicar migraciones (crea las tablas automáticamente)
flask db upgrade
```

### Opción 2: Crear Manualmente (Sin Migraciones)

Si prefieres crear la tabla manualmente sin usar Flask-Migrate:

```sql
-- Conectarse a MySQL
mysql -u root -p

-- Crear la base de datos
CREATE DATABASE flask_acacdemy_db;

-- Usar la base de datos
USE flask_acacdemy_db;

-- Crear la tabla course
CREATE TABLE course (
    id_course INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    instructor VARCHAR(100) NOT NULL,
    duration DECIMAL(10, 2) NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

-- Verificar que se creó la tabla
DESCRIBE course;

-- Salir
exit;
```

## 📝 Insertar Datos de Prueba

```sql
-- Conectarse a MySQL
mysql -u root -p

-- Seleccionar la base de datos
USE flask_acacdemy_db;

-- Insertar cursos de ejemplo
INSERT INTO course (name, instructor, duration) VALUES 
('Python Básico', 'Dr. Juan Pérez', 40.00),
('Flask Avanzado', 'María García', 60.00),
('MySQL Database Design', 'Carlos Rodríguez', 35.50),
('JavaScript ES6+', 'Ana Martínez', 45.00),
('React & Redux', 'Luis Fernández', 55.00);

-- Ver los datos insertados
SELECT * FROM course;
```

## 🔍 Comandos Útiles de MySQL

### Gestión de Base de Datos

```sql
-- Ver todas las bases de datos
SHOW DATABASES;

-- Seleccionar una base de datos
USE flask_acacdemy_db;

-- Eliminar una base de datos (¡CUIDADO!)
DROP DATABASE flask_acacdemy_db;
```

### Gestión de Tablas

```sql
-- Ver todas las tablas
SHOW TABLES;

-- Ver estructura de una tabla
DESCRIBE course;

-- Ver creación de tabla
SHOW CREATE TABLE course;

-- Eliminar una tabla (¡CUIDADO!)
DROP TABLE course;
```

### Consultas de Datos

```sql
-- Ver todos los cursos
SELECT * FROM course;

-- Ver cursos específicos
SELECT * FROM course WHERE id_course = 1;

-- Contar cursos
SELECT COUNT(*) FROM course;

-- Buscar por nombre
SELECT * FROM course WHERE name LIKE '%Python%';

-- Ordenar por duración
SELECT * FROM course ORDER BY duration DESC;
```

### Modificar Datos

```sql
-- Actualizar un curso
UPDATE course 
SET name = 'Python Avanzado', duration = 50.00 
WHERE id_course = 1;

-- Eliminar un curso
DELETE FROM course WHERE id_course = 1;

-- Eliminar todos los datos (¡CUIDADO!)
TRUNCATE TABLE course;
```

## 🔐 Crear Usuario Específico para la Aplicación

Por seguridad, es recomendable crear un usuario específico en lugar de usar root:

```sql
-- Crear usuario
CREATE USER 'flask_user'@'localhost' IDENTIFIED BY 'contraseña_segura';

-- Dar permisos solo a la base de datos específica
GRANT ALL PRIVILEGES ON flask_acacdemy_db.* TO 'flask_user'@'localhost';

-- Aplicar cambios
FLUSH PRIVILEGES;

-- Verificar permisos
SHOW GRANTS FOR 'flask_user'@'localhost';
```

Actualizar `.env`:

```env
DB_USER=flask_user
DB_PASSWORD=contraseña_segura
DB_HOST=localhost
DB_PORT=3306
DB_NAME=flask_acacdemy_db
```

## 🛠️ Solución de Problemas

### Error: "Access denied for user 'root'@'localhost'"

```bash
# Opción 1: Resetear contraseña de MySQL
# En macOS
brew services stop mysql
mysqld_safe --skip-grant-tables &
mysql -u root
USE mysql;
ALTER USER 'root'@'localhost' IDENTIFIED BY 'nueva_contraseña';
FLUSH PRIVILEGES;
exit;
killall mysqld
brew services start mysql

# Opción 2: Verificar credenciales en .env
# Asegúrate de que DB_PASSWORD coincida con tu contraseña MySQL
```

### Error: "Unknown database 'flask_acacdemy_db'"

```sql
-- Crear la base de datos
mysql -u root -p
CREATE DATABASE flask_acacdemy_db;
exit;
```

### Error: "Can't connect to MySQL server"

```bash
# Verificar que MySQL está corriendo
# macOS
brew services list | grep mysql
brew services start mysql

# Linux
sudo systemctl status mysql
sudo systemctl start mysql

# Windows
# Iniciar MySQL desde Servicios de Windows
```

### Error: "Unknown column 'course.id_course'"

Esto significa que la tabla no tiene el campo correcto. Soluciones:

```bash
# Opción 1: Ejecutar migraciones
flask db upgrade

# Opción 2: Recrear la tabla manualmente
mysql -u root -p
USE flask_acacdemy_db;
DROP TABLE course;
# Luego crear la tabla con el script SQL de arriba
```

## 📊 Backup y Restore

### Crear Backup

```bash
# Backup de toda la base de datos
mysqldump -u root -p flask_acacdemy_db > backup.sql

# Backup solo de la estructura
mysqldump -u root -p --no-data flask_acacdemy_db > estructura.sql

# Backup solo de los datos
mysqldump -u root -p --no-create-info flask_acacdemy_db > datos.sql
```

### Restaurar Backup

```bash
# Restaurar desde backup
mysql -u root -p flask_acacdemy_db < backup.sql
```

## ✅ Verificación Final

Ejecuta estos comandos para verificar que todo está configurado correctamente:

```sql
-- Conectarse
mysql -u root -p

-- Verificar base de datos
SHOW DATABASES LIKE 'flask_acacdemy_db';

-- Usar base de datos
USE flask_acacdemy_db;

-- Verificar tabla
SHOW TABLES;

-- Ver estructura
DESCRIBE course;

-- Ver datos (si hay)
SELECT * FROM course;
```

Si todo muestra resultados correctos, ¡tu base de datos está lista! 🎉

## 📚 Recursos Adicionales

- [MySQL Documentation](https://dev.mysql.com/doc/)
- [MySQL Workbench](https://www.mysql.com/products/workbench/) - GUI para MySQL
- [phpMyAdmin](https://www.phpmyadmin.net/) - Alternativa web para gestión

---

**¿Problemas?** Revisa la sección de Solución de Problemas o consulta la documentación oficial de MySQL.