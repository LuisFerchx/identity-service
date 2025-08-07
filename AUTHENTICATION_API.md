# API de Autenticación JWT - Identity Service

## Descripción General

Este servicio proporciona un sistema completo de autenticación basado en JWT (JSON Web Tokens) que permite a los usuarios registrarse, iniciar sesión, gestionar sus perfiles y renovar tokens de acceso de forma segura.

## Características Principales

- ✅ **Autenticación JWT**: Tokens de acceso y refresh
- ✅ **Registro de usuarios**: Con validación de contraseñas
- ✅ **Login flexible**: Con username o email
- ✅ **Gestión de perfiles**: Ver y actualizar información de usuario
- ✅ **Cambio de contraseña**: Seguro y validado
- ✅ **Renovación de tokens**: Automática con token de refresh
- ✅ **Documentación completa**: Con ejemplos y respuestas

## Endpoints de Autenticación

### 1. Registro de Usuario
```
POST /api/auth/register/
```

**Descripción**: Crea un nuevo usuario en el sistema con validación de contraseña y retorna tokens JWT.

**Datos requeridos**:
```json
{
    "username": "nuevo_usuario",
    "email": "nuevo@ejemplo.com",
    "password": "Contraseña123!",
    "password2": "Contraseña123!",
    "first_name": "Nuevo",
    "last_name": "Usuario"
}
```

**Respuesta exitosa (201)**:
```json
{
    "access": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...",
    "refresh": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...",
    "user": {
        "id": 2,
        "username": "nuevo_usuario",
        "email": "nuevo@ejemplo.com",
        "first_name": "Nuevo",
        "last_name": "Usuario"
    }
}
```

### 2. Inicio de Sesión
```
POST /api/auth/login/
```

**Descripción**: Autentica un usuario con username/email y contraseña, retornando tokens JWT.

**Datos requeridos**:
```json
{
    "username": "usuario_ejemplo",
    "password": "Contraseña123!"
}
```

**Respuesta exitosa (200)**:
```json
{
    "access": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...",
    "refresh": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...",
    "user": {
        "id": 1,
        "username": "usuario_ejemplo",
        "email": "usuario@ejemplo.com",
        "first_name": "Usuario",
        "last_name": "Ejemplo"
    }
}
```

### 3. Renovación de Token
```
POST /api/auth/token/refresh/
```

**Descripción**: Renueva el token de acceso usando el token de refresh.

**Datos requeridos**:
```json
{
    "refresh": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9..."
}
```

**Respuesta exitosa (200)**:
```json
{
    "access": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9..."
}
```

### 4. Obtener Perfil de Usuario
```
GET /api/auth/profile/
```

**Descripción**: Retorna la información del perfil del usuario autenticado.

**Headers requeridos**:
```
Authorization: Bearer <access_token>
```

**Respuesta exitosa (200)**:
```json
{
    "id": 1,
    "username": "usuario_ejemplo",
    "email": "usuario@ejemplo.com",
    "first_name": "Usuario",
    "last_name": "Ejemplo",
    "is_active": true,
    "date_joined": "2024-01-15T10:30:00Z",
    "last_login": "2024-01-15T14:45:00Z"
}
```

### 5. Actualizar Perfil de Usuario
```
PUT /api/auth/profile/
```

**Descripción**: Permite al usuario autenticado actualizar su información de perfil.

**Headers requeridos**:
```
Authorization: Bearer <access_token>
```

**Datos opcionales**:
```json
{
    "email": "nuevo_email@ejemplo.com",
    "first_name": "Nuevo Nombre",
    "last_name": "Nuevo Apellido"
}
```

**Respuesta exitosa (200)**:
```json
{
    "id": 1,
    "username": "usuario_ejemplo",
    "email": "nuevo_email@ejemplo.com",
    "first_name": "Nuevo Nombre",
    "last_name": "Nuevo Apellido",
    "is_active": true,
    "date_joined": "2024-01-15T10:30:00Z",
    "last_login": "2024-01-15T14:45:00Z"
}
```

### 6. Cambiar Contraseña
```
POST /api/auth/password/change/
```

**Descripción**: Permite a un usuario autenticado cambiar su contraseña.

**Headers requeridos**:
```
Authorization: Bearer <access_token>
```

**Datos requeridos**:
```json
{
    "old_password": "ContraseñaActual123!",
    "new_password": "NuevaContraseña456!",
    "new_password2": "NuevaContraseña456!"
}
```

**Respuesta exitosa (200)**:
```json
{
    "detail": "Contraseña cambiada exitosamente"
}
```

## Configuración JWT

### Configuración en settings.py
```python
SIMPLE_JWT = {
    'ACCESS_TOKEN_LIFETIME': timedelta(minutes=60),
    'REFRESH_TOKEN_LIFETIME': timedelta(days=1),
    'ROTATE_REFRESH_TOKENS': False,
    'BLACKLIST_AFTER_ROTATION': True,
    'UPDATE_LAST_LOGIN': False,

    'ALGORITHM': 'HS256',
    'SIGNING_KEY': SECRET_KEY,
    'VERIFYING_KEY': None,
    'AUDIENCE': None,
    'ISSUER': None,

    'AUTH_HEADER_TYPES': ('Bearer',),
    'AUTH_HEADER_NAME': 'HTTP_AUTHORIZATION',
    'USER_ID_FIELD': 'id',
    'USER_ID_CLAIM': 'user_id',

    'AUTH_TOKEN_CLASSES': ('rest_framework_simplejwt.tokens.AccessToken',),
    'TOKEN_TYPE_CLAIM': 'token_type',

    'JTI_CLAIM': 'jti',

    'SLIDING_TOKEN_REFRESH_EXP_CLAIM': 'refresh_exp',
    'SLIDING_TOKEN_LIFETIME': timedelta(minutes=5),
    'SLIDING_TOKEN_REFRESH_LIFETIME': timedelta(days=1),
}
```

## Ejemplos de Uso

### Registro y Login con cURL

#### 1. Registrar un nuevo usuario
```bash
curl -X POST "http://localhost:8000/api/auth/register/" \
  -H "Content-Type: application/json" \
  -d '{
    "username": "nuevo_usuario",
    "email": "nuevo@ejemplo.com",
    "password": "Contraseña123!",
    "password2": "Contraseña123!",
    "first_name": "Nuevo",
    "last_name": "Usuario"
  }'
```

#### 2. Iniciar sesión
```bash
curl -X POST "http://localhost:8000/api/auth/login/" \
  -H "Content-Type: application/json" \
  -d '{
    "username": "nuevo_usuario",
    "password": "Contraseña123!"
  }'
```

#### 3. Obtener perfil (con token)
```bash
curl -X GET "http://localhost:8000/api/auth/profile/" \
  -H "Authorization: Bearer eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9..."
```

#### 4. Renovar token
```bash
curl -X POST "http://localhost:8000/api/auth/token/refresh/" \
  -H "Content-Type: application/json" \
  -d '{
    "refresh": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9..."
  }'
```

### Uso con JavaScript/Fetch

#### Login
```javascript
const loginData = {
    username: 'usuario_ejemplo',
    password: 'Contraseña123!'
};

fetch('http://localhost:8000/api/auth/login/', {
    method: 'POST',
    headers: {
        'Content-Type': 'application/json',
    },
    body: JSON.stringify(loginData)
})
.then(response => response.json())
.then(data => {
    // Guardar tokens
    localStorage.setItem('access_token', data.access);
    localStorage.setItem('refresh_token', data.refresh);
    console.log('Usuario logueado:', data.user);
})
.catch(error => console.error('Error:', error));
```

#### Acceso a API protegida
```javascript
const token = localStorage.getItem('access_token');

fetch('http://localhost:8000/api/users/', {
    method: 'GET',
    headers: {
        'Authorization': `Bearer ${token}`,
        'Content-Type': 'application/json',
    }
})
.then(response => response.json())
.then(data => console.log('Datos:', data))
.catch(error => console.error('Error:', error));
```

## Validaciones y Seguridad

### Validación de Contraseñas
- Mínimo 8 caracteres
- No puede ser similar al username
- No puede ser una contraseña común
- Debe contener al menos un número

### Validación de Email
- Formato de email válido
- Email único en el sistema

### Validación de Username
- Username único en el sistema
- Solo caracteres alfanuméricos y guiones bajos

### Seguridad JWT
- Tokens firmados con HS256
- Access token expira en 60 minutos
- Refresh token expira en 1 día
- Blacklist de tokens rotados

## Códigos de Error Comunes

### 400 Bad Request
```json
{
    "username": ["Ya existe un usuario con este nombre de usuario."],
    "email": ["Ya existe un usuario con este email."],
    "password": ["Las contraseñas no coinciden."]
}
```

### 401 Unauthorized
```json
{
    "detail": "Credenciales inválidas. Verifica tu usuario/email y contraseña."
}
```

### 403 Forbidden
```json
{
    "detail": "Tu cuenta está desactivada. Contacta al administrador."
}
```

## Flujo de Autenticación Recomendado

1. **Registro**: Usuario se registra y recibe tokens
2. **Login**: Usuario inicia sesión y recibe tokens
3. **Uso de API**: Usar access token en headers
4. **Renovación**: Usar refresh token cuando access token expire
5. **Logout**: Eliminar tokens del cliente

## Notas Importantes

1. **Almacenamiento de Tokens**: Guardar tokens de forma segura (localStorage, sessionStorage, cookies seguras)
2. **Renovación Automática**: Implementar renovación automática antes de que expire el access token
3. **Logout**: Eliminar tokens del cliente al cerrar sesión
4. **HTTPS**: Usar HTTPS en producción para proteger los tokens
5. **Validación**: Validar tokens en el cliente antes de hacer requests

## Integración con Frontend

### React/Next.js
```javascript
// Hook personalizado para autenticación
const useAuth = () => {
    const [user, setUser] = useState(null);
    const [token, setToken] = useState(null);

    const login = async (credentials) => {
        const response = await fetch('/api/auth/login/', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(credentials)
        });
        
        if (response.ok) {
            const data = await response.json();
            setUser(data.user);
            setToken(data.access);
            localStorage.setItem('refresh_token', data.refresh);
            return data;
        }
        throw new Error('Login failed');
    };

    const logout = () => {
        setUser(null);
        setToken(null);
        localStorage.removeItem('refresh_token');
    };

    return { user, token, login, logout };
};
```

### Vue.js
```javascript
// Plugin de autenticación
const authPlugin = {
    install(app) {
        app.config.globalProperties.$auth = {
            async login(credentials) {
                const response = await fetch('/api/auth/login/', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify(credentials)
                });
                
                if (response.ok) {
                    const data = await response.json();
                    localStorage.setItem('access_token', data.access);
                    localStorage.setItem('refresh_token', data.refresh);
                    return data;
                }
                throw new Error('Login failed');
            },
            
            logout() {
                localStorage.removeItem('access_token');
                localStorage.removeItem('refresh_token');
            }
        };
    }
};
```

## Soporte y Mantenimiento

Para problemas o preguntas sobre la autenticación:
1. Revisar la documentación en `/api/docs/`
2. Verificar los logs del servidor
3. Comprobar la configuración JWT en settings.py
4. Validar el formato de los tokens 