# Guía para Crear Superusuarios con Compañía

## Descripción

Se ha personalizado el comando `createsuperuser` de Django para permitir la selección de una compañía durante la creación del superusuario. Como los campos `party` y `company` son obligatorios en el modelo User, el comando maneja automáticamente la creación de estos registros.

## Cambios Realizados

### 1. Modelo User (Campos Obligatorios)

El modelo `User` tiene los campos `party` y `company` como obligatorios:

```python
class User(AbstractUser, BaseModel):
    party = models.ForeignKey(Party, on_delete=models.DO_NOTHING)
    company = models.ForeignKey(Company, on_delete=models.DO_NOTHING)
    
    def __str__(self):
        return f"{self.first_name} {self.last_name}"
```

### 2. Comando Personalizado Mejorado

Se creó un comando personalizado en `users/management/commands/createsuperuser_with_company.py` que:

- **Crea automáticamente un Party** para el usuario
- **Permite seleccionar una Compañía** existente
- **Maneja todas las validaciones** necesarias
- **Funciona con pyenv** y entornos virtuales

## Uso del Comando

### Comando Básico (Interactivo)

```bash
# Activar entorno de pyenv
pyenv activate 3.11.9/envs/env

# Ejecutar el comando
python manage.py createsuperuser_with_company
```

**Flujo interactivo:**
1. Solicita nombre de usuario
2. Solicita email
3. Solicita contraseña (con confirmación)
4. Muestra lista de compañías disponibles
5. Permite seleccionar una compañía
6. Crea automáticamente el party del usuario
7. Crea el superusuario con party y compañía asignados

### Comando con Parámetros

```bash
# Crear superusuario con todos los parámetros
python manage.py createsuperuser_with_company --username admin --email admin@example.com --company 1

# Crear superusuario sin asignar compañía
python manage.py createsuperuser_with_company --username admin --email admin@example.com

# Crear superusuario en modo no interactivo
python manage.py createsuperuser_with_company --username admin --email admin@example.com --noinput
```

### Parámetros Disponibles

- `--username`: Nombre de usuario del superusuario
- `--email`: Email del superusuario
- `--company`: ID de la compañía para asignar (tipo int)
- `--noinput`: No solicitar entrada interactiva

## Preparación de Datos

### 1. Crear Datos de Muestra

Antes de usar el comando, es recomendable crear algunos datos de muestra:

```bash
# Activar entorno de pyenv
pyenv activate 3.11.9/envs/env

# Crear datos de muestra
python manage.py create_sample_data
```

Este comando creará:
- 3 países (España, México, Argentina)
- 3 estados (Madrid, Ciudad de México, Buenos Aires)
- 3 parties para compañías
- 3 compañías de ejemplo

### 2. Verificar Compañías Disponibles

```bash
# Activar entorno de pyenv
pyenv activate 3.11.9/envs/env

# Abrir shell de Django
python manage.py shell
```

```python
from users.models import Company
for company in Company.objects.all():
    print(f"ID: {company.id}, Nombre: {company.name}")
```

## Ejemplos de Uso

### Ejemplo 1: Crear Superusuario Interactivo

```bash
$ pyenv activate 3.11.9/envs/env
$ python manage.py createsuperuser_with_company
🚀 Creando superusuario con selección de compañía...
Nombre de usuario: admin
Email: admin@example.com
Contraseña: 
Contraseña (confirmación): 

🏢 Compañías disponibles:
1. Empresa Ejemplo S.L. (ID: 1)
2. Tech Solutions Inc. (ID: 2)
3. Innovación Digital S.A. (ID: 3)
0. No asignar compañía

Selecciona una compañía (0-3): 1
✅ Compañía seleccionada: Empresa Ejemplo S.L.

✅ Superusuario "admin" creado exitosamente
📋 Party creado: USER_ADMIN
🏢 Asignado a la compañía: Empresa Ejemplo S.L.
```

### Ejemplo 2: Crear Superusuario con Parámetros

```bash
$ pyenv activate 3.11.9/envs/env
$ python manage.py createsuperuser_with_company --username admin --email admin@example.com --company 2
🚀 Creando superusuario con selección de compañía...
✅ Compañía seleccionada: Tech Solutions Inc. (ID: 2)
Contraseña: 
Contraseña (confirmación): 

✅ Superusuario "admin" creado exitosamente
📋 Party creado: USER_ADMIN
🏢 Asignado a la compañía: Tech Solutions Inc.
```

### Ejemplo 3: Sin Compañías Disponibles

```bash
$ pyenv activate 3.11.9/envs/env
$ python manage.py createsuperuser_with_company
🚀 Creando superusuario con selección de compañía...
Nombre de usuario: admin
Email: admin@example.com
Contraseña: 
Contraseña (confirmación): 

⚠️  No hay compañías disponibles en el sistema

✅ Superusuario "admin" creado exitosamente
📋 Party creado: USER_ADMIN
⚠️  No se asignó ninguna compañía
```

## Funcionalidades Automáticas

### 1. Creación Automática de Party

El comando crea automáticamente un Party para cada usuario con:

- **Código único**: `USER_<USERNAME>`
- **Tipo**: `INDIVIDUAL`
- **Documento**: `USER_<USERNAME>`
- **Nacionalidad**: `ES`
- **Origen**: `INTERNAL`

### 2. Validación de Códigos Únicos

El comando verifica que los códigos de Party sean únicos y agrega sufijos si es necesario:

- `USER_ADMIN` → `USER_ADMIN_1` → `USER_ADMIN_2` (si ya existen)

## Validaciones

El comando incluye las siguientes validaciones:

### 1. Validación de Email
- Formato de email válido
- Email único en el sistema

### 2. Validación de Username
- Username único en el sistema
- No puede estar vacío

### 3. Validación de Contraseña
- No puede estar vacía
- Confirmación debe coincidir

### 4. Validación de Compañía
- ID de compañía debe existir
- Lista de compañías disponibles

## Manejo de Errores

### Error: Usuario ya existe
```
CommandError: El usuario "admin" ya existe
```

### Error: Email ya existe
```
CommandError: El email "admin@example.com" ya está en uso
```

### Error: Email inválido
```
CommandError: Email inválido
```

### Error: Compañía no existe
```
CommandError: La compañía con ID 999 no existe
```

### Error: No hay compañías disponibles
```
Warning: No hay compañías disponibles en el sistema
```

## Casos de Uso

### 1. Desarrollo Local
```bash
# Activar entorno
pyenv activate 3.11.9/envs/env

# Crear datos de muestra
python manage.py create_sample_data

# Crear superusuario para desarrollo
python manage.py createsuperuser_with_company --username dev --email dev@localhost
```

### 2. Producción
```bash
# Activar entorno
pyenv activate 3.11.9/envs/env

# Crear superusuario en producción (modo no interactivo)
python manage.py createsuperuser_with_company --username admin --email admin@company.com --company 1 --noinput
```

### 3. Testing
```bash
# Activar entorno
pyenv activate 3.11.9/envs/env

# Crear superusuario para testing
python manage.py createsuperuser_with_company --username test --email test@example.com --company 2
```

### 4. Primer Usuario (Sin Datos)
```bash
# Activar entorno
pyenv activate 3.11.9/envs/env

# Crear el primer superusuario sin datos previos
python manage.py createsuperuser_with_company --username admin --email admin@example.com
# El comando creará automáticamente el party del usuario
```

## Integración con Django Admin

Los superusuarios creados con este comando tendrán acceso completo al Django Admin y podrán:

1. **Acceder al admin**: `http://localhost:8000/admin/`
2. **Gestionar usuarios**: Ver, crear, editar y eliminar usuarios
3. **Gestionar compañías**: Ver, crear, editar y eliminar compañías
4. **Gestionar parties**: Ver, crear, editar y eliminar parties
5. **Gestionar direcciones**: Ver, crear, editar y eliminar direcciones
6. **Gestionar atributos**: Ver, crear, editar y eliminar atributos

## Migraciones

Si ya tienes datos en la base de datos, necesitarás ejecutar migraciones:

```bash
# Activar entorno
pyenv activate 3.11.9/envs/env

# Crear migraciones para los cambios del modelo
python manage.py makemigrations

# Aplicar migraciones
python manage.py migrate
```

## Scripts de Automatización

### Script para Setup Completo con pyenv

```bash
#!/bin/bash
echo "🚀 Configurando Identity Service con pyenv..."

# Activar entorno de pyenv
pyenv activate 3.11.9/envs/env

# Crear migraciones
echo "📝 Creando migraciones..."
python manage.py makemigrations

# Aplicar migraciones
echo "🔄 Aplicando migraciones..."
python manage.py migrate

# Crear datos de muestra
echo "📊 Creando datos de muestra..."
python manage.py create_sample_data --noinput

# Crear superusuario
echo "👤 Creando superusuario..."
python manage.py createsuperuser_with_company --username admin --email admin@example.com --company 1 --noinput

echo "✅ Configuración completada!"
echo "🌐 Accede al admin en: http://localhost:8000/admin/"
echo "📚 Documentación API en: http://localhost:8000/api/docs/"
```

### Script para Testing con pyenv

```bash
#!/bin/bash
echo "🧪 Configurando entorno de testing con pyenv..."

# Activar entorno de pyenv
pyenv activate 3.11.9/envs/env

# Crear datos de muestra
python manage.py create_sample_data --noinput

# Crear superusuario de testing
python manage.py createsuperuser_with_company --username test --email test@example.com --company 2 --noinput

echo "✅ Entorno de testing configurado!"
```

## Estructura de Datos Creados

### Party del Usuario
```python
{
    'code': 'USER_ADMIN',
    'first_name': 'admin',
    'last_name': '',
    'document_type': 'other',
    'document_number': 'USER_admin',
    'nationality': 'ES',
    'type': 'INDIVIDUAL',
    'origin': 'INTERNAL'
}
```

## Notas Importantes

1. **Campos Obligatorios**: Los campos `party` y `company` son obligatorios, por lo que el comando los crea automáticamente si es necesario.

2. **Compatibilidad**: El comando es compatible con pyenv y entornos virtuales.

3. **Seguridad**: Los superusuarios tienen todos los permisos del sistema.

4. **Multi-tenancy**: Este enfoque permite implementar un sistema multi-tenant donde cada usuario está asociado a una compañía específica.

5. **Automatización**: El comando maneja automáticamente la creación de datos necesarios.

6. **Transacciones**: Todas las operaciones se ejecutan dentro de una transacción para garantizar consistencia.

## Troubleshooting

### Problema: Error de campo obligatorio
**Solución**: El comando maneja automáticamente la creación de party y company. Si persiste el error, verifica que las migraciones estén aplicadas.

### Problema: No se muestran compañías
**Solución**: Ejecuta `python manage.py create_sample_data` para crear datos de muestra.

### Problema: Error de migración
**Solución**: Ejecuta `python manage.py makemigrations` y `python manage.py migrate`.

### Problema: Comando no encontrado
**Solución**: Verifica que los archivos estén en la ubicación correcta:
```
users/
├── management/
│   ├── __init__.py
│   └── commands/
│       ├── __init__.py
│       ├── createsuperuser_with_company.py
│       └── create_sample_data.py
```

### Problema: Error de importación
**Solución**: Verifica que el modelo `User` esté correctamente configurado en `settings.py`:
```python
AUTH_USER_MODEL = 'users.User'
```

### Problema: pyenv no encontrado
**Solución**: Verifica que pyenv esté instalado y configurado:
```bash
# Verificar instalación
pyenv --version

# Verificar entornos disponibles
pyenv versions

# Activar entorno
pyenv activate 3.11.9/envs/env
``` 