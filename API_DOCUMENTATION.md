# Documentación de la API - Identity Service

## Descripción General

Este servicio de identidad proporciona una API REST completa para la gestión de usuarios, empresas, personas físicas, direcciones y atributos dinámicos. La documentación de la API se genera automáticamente usando **drf-spectacular**.

## Endpoints de Documentación

### 1. Esquema OpenAPI (JSON)
```
GET /api/schema/
```
Retorna el esquema OpenAPI 3.0 en formato JSON que puede ser utilizado por herramientas de terceros.

### 2. Swagger UI
```
GET /api/docs/
```
Interfaz web interactiva de Swagger que permite:
- Explorar todos los endpoints disponibles
- Probar las APIs directamente desde el navegador
- Ver ejemplos de request/response
- Ejecutar consultas con autenticación

### 3. ReDoc
```
GET /api/redoc/
```
Documentación alternativa con una interfaz más limpia y organizada, ideal para desarrolladores.

## Estructura de la API

### Autenticación
Todas las APIs requieren autenticación mediante Token Authentication:
```
Authorization: Token <your-token-here>
```

### Endpoints Principales

#### 1. Usuarios (`/api/users/`)
- **GET** `/api/users/` - Listar usuarios
- **POST** `/api/users/` - Crear usuario
- **GET** `/api/users/{id}/` - Obtener usuario específico
- **PUT** `/api/users/{id}/` - Actualizar usuario
- **PATCH** `/api/users/{id}/` - Actualizar usuario parcialmente
- **DELETE** `/api/users/{id}/` - Eliminar usuario

#### 2. Personas Físicas (`/api/parties/`)
- **GET** `/api/parties/` - Listar personas físicas
- **POST** `/api/parties/` - Crear persona física
- **GET** `/api/parties/{id}/` - Obtener persona física específica
- **PUT** `/api/parties/{id}/` - Actualizar persona física
- **PATCH** `/api/parties/{id}/` - Actualizar persona física parcialmente
- **DELETE** `/api/parties/{id}/` - Eliminar persona física

#### 3. Empresas (`/api/companies/`)
- **GET** `/api/companies/` - Listar empresas
- **POST** `/api/companies/` - Crear empresa
- **GET** `/api/companies/{id}/` - Obtener empresa específica
- **PUT** `/api/companies/{id}/` - Actualizar empresa
- **PATCH** `/api/companies/{id}/` - Actualizar empresa parcialmente
- **DELETE** `/api/companies/{id}/` - Eliminar empresa
- **GET** `/api/companies/{id}/party_details/` - Obtener detalles del Party de la empresa

#### 4. Direcciones (`/api/addresses/`)
- **GET** `/api/addresses/` - Listar direcciones
- **POST** `/api/addresses/` - Crear dirección
- **GET** `/api/addresses/{id}/` - Obtener dirección específica
- **PUT** `/api/addresses/{id}/` - Actualizar dirección
- **PATCH** `/api/addresses/{id}/` - Actualizar dirección parcialmente
- **DELETE** `/api/addresses/{id}/` - Eliminar dirección

#### 5. Atributos (`/api/attributes/`)
- **GET** `/api/attributes/` - Listar atributos
- **POST** `/api/attributes/` - Crear atributo
- **GET** `/api/attributes/{id}/` - Obtener atributo específico
- **PUT** `/api/attributes/{id}/` - Actualizar atributo
- **PATCH** `/api/attributes/{id}/` - Actualizar atributo parcialmente
- **DELETE** `/api/attributes/{id}/` - Eliminar atributo

## Ejemplos de Uso

### Crear una Persona Física
```bash
curl -X POST "http://localhost:8000/api/parties/" \
  -H "Authorization: Token your-token-here" \
  -H "Content-Type: application/json" \
  -d '{
    "code": "P001",
    "first_name": "Juan",
    "last_name": "Pérez",
    "document_type": "DNI",
    "document_number": "12345678",
    "date_of_birth": "1990-01-01",
    "place_of_birth": "Madrid",
    "nationality": "ES",
    "gender": "M",
    "marital_status": "SINGLE",
    "type": "INDIVIDUAL",
    "origin": "INTERNAL"
  }'
```

### Crear una Empresa
```bash
curl -X POST "http://localhost:8000/api/companies/" \
  -H "Authorization: Token your-token-here" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Empresa Ejemplo S.L.",
    "party": {
      "code": "C001",
      "document_type": "CIF",
      "document_number": "B12345678",
      "nationality": "ES",
      "type": "COMPANY",
      "origin": "INTERNAL"
    }
  }'
```

### Obtener Detalles del Party de una Empresa
```bash
curl -X GET "http://localhost:8000/api/companies/1/party_details/" \
  -H "Authorization: Token your-token-here"
```

## Configuración de drf-spectacular

### Instalación
```bash
pip install drf-spectacular
```

### Configuración en settings.py
```python
INSTALLED_APPS = [
    # ... otras apps
    'drf_spectacular',
]

REST_FRAMEWORK = {
    # ... otras configuraciones
    'DEFAULT_SCHEMA_CLASS': 'drf_spectacular.openapi.AutoSchema',
}

SPECTACULAR_SETTINGS = {
    'TITLE': 'Identity Service API',
    'DESCRIPTION': 'API para gestión de identidades, usuarios, empresas y direcciones',
    'VERSION': '1.0.0',
    'SERVE_INCLUDE_SCHEMA': False,
    'COMPONENT_SPLIT_REQUEST': True,
    'SCHEMA_PATH_PREFIX': '/api/',
    'TAGS': [
        {'name': 'users', 'description': 'Operaciones relacionadas con usuarios'},
        {'name': 'parties', 'description': 'Operaciones relacionadas con personas físicas'},
        {'name': 'companies', 'description': 'Operaciones relacionadas con empresas'},
        {'name': 'addresses', 'description': 'Operaciones relacionadas con direcciones'},
        {'name': 'attributes', 'description': 'Operaciones relacionadas con atributos'},
    ],
}
```

### URLs de Documentación
```python
from drf_spectacular.views import SpectacularAPIView, SpectacularRedocView, SpectacularSwaggerView

urlpatterns = [
    # ... otras URLs
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('api/docs/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
    path('api/redoc/', SpectacularRedocView.as_view(url_name='schema'), name='redoc'),
]
```

## Características de la Documentación

### 1. Ejemplos Automáticos
Cada serializer incluye ejemplos de datos que se muestran automáticamente en la documentación.

### 2. Descripciones Detalladas
- Cada endpoint tiene una descripción clara de su propósito
- Los campos incluyen textos de ayuda explicativos
- Los ViewSets tienen documentación completa de sus operaciones

### 3. Organización por Tags
La API está organizada en 5 categorías principales:
- **users**: Gestión de usuarios del sistema
- **parties**: Gestión de personas físicas
- **companies**: Gestión de empresas
- **addresses**: Gestión de direcciones
- **attributes**: Gestión de atributos dinámicos

### 4. Validaciones y Errores
La documentación incluye:
- Códigos de estado HTTP esperados
- Formatos de respuesta de error
- Validaciones de campos requeridos

## Desarrollo y Mantenimiento

### Agregar Nuevos Endpoints
1. Crear el serializer con decoradores `@extend_schema_serializer`
2. Crear el ViewSet con decoradores `@extend_schema_view`
3. Agregar ejemplos y descripciones detalladas
4. Registrar en el router

### Actualizar Documentación
```bash
# Regenerar el esquema
python manage.py spectacular --file schema.yml
```

### Personalizar la Documentación
- Modificar `SPECTACULAR_SETTINGS` en settings.py
- Agregar más ejemplos en los serializers
- Personalizar las descripciones de los ViewSets

## Herramientas de Desarrollo

### Swagger UI
- Interfaz interactiva para probar APIs
- Autocompletado de parámetros
- Visualización de esquemas

### ReDoc
- Interfaz más limpia y profesional
- Mejor para documentación de referencia
- Navegación más intuitiva

### OpenAPI Schema
- Formato estándar compatible con múltiples herramientas
- Puede ser importado en Postman, Insomnia, etc.
- Útil para generación de código cliente

## Notas Importantes

1. **Autenticación**: Todas las APIs requieren token de autenticación
2. **Paginación**: Los endpoints de listado incluyen paginación automática
3. **Validación**: Los datos se validan automáticamente según los modelos
4. **Relaciones**: Las empresas tienen una relación obligatoria con Party
5. **Campos de Solo Lectura**: Algunos campos como `id` y `date_joined` son de solo lectura

## Soporte

Para problemas o preguntas sobre la documentación de la API:
1. Revisar la documentación en `/api/docs/`
2. Consultar el esquema OpenAPI en `/api/schema/`
3. Verificar los ejemplos incluidos en cada endpoint 