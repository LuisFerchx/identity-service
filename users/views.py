from rest_framework import viewsets, permissions, status
from rest_framework.response import Response
from rest_framework.decorators import action
from rest_framework.views import APIView
from rest_framework.permissions import AllowAny, IsAuthenticated
from django.shortcuts import get_object_or_404
from drf_spectacular.utils import extend_schema, extend_schema_view, OpenApiParameter, OpenApiExample
from rest_framework_simplejwt.views import TokenRefreshView
from .models import User, Address, Party, Company, Attribute
from .serializers import (
    UserSerializer, AddressSerializer, PartySerializer,
    CompanySerializer, CompanyListSerializer, AttributeSerializer,
    LoginSerializer, RegisterSerializer, PasswordChangeSerializer,
    UserProfileSerializer, RefreshTokenSerializer
)


@extend_schema_view(
    list=extend_schema(
        summary="Listar usuarios",
        description="Obtiene una lista paginada de todos los usuarios del sistema",
        tags=["users"]
    ),
    create=extend_schema(
        summary="Crear usuario",
        description="Crea un nuevo usuario en el sistema",
        tags=["users"]
    ),
    retrieve=extend_schema(
        summary="Obtener usuario",
        description="Obtiene los detalles de un usuario específico por su ID",
        tags=["users"]
    ),
    update=extend_schema(
        summary="Actualizar usuario",
        description="Actualiza completamente la información de un usuario",
        tags=["users"]
    ),
    partial_update=extend_schema(
        summary="Actualizar usuario parcialmente",
        description="Actualiza parcialmente la información de un usuario",
        tags=["users"]
    ),
    destroy=extend_schema(
        summary="Eliminar usuario",
        description="Elimina un usuario del sistema",
        tags=["users"]
    ),
)
class UserViewSet(viewsets.ModelViewSet):
    """
    ViewSet para gestionar usuarios del sistema.
    
    Proporciona operaciones CRUD completas para usuarios incluyendo:
    - Listado de usuarios
    - Creación de nuevos usuarios
    - Consulta de usuarios específicos
    - Actualización de información de usuarios
    - Eliminación de usuarios
    """
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticated]


@extend_schema_view(
    list=extend_schema(
        summary="Listar direcciones",
        description="Obtiene una lista paginada de todas las direcciones",
        tags=["addresses"]
    ),
    create=extend_schema(
        summary="Crear dirección",
        description="Crea una nueva dirección en el sistema",
        tags=["addresses"]
    ),
    retrieve=extend_schema(
        summary="Obtener dirección",
        description="Obtiene los detalles de una dirección específica por su ID",
        tags=["addresses"]
    ),
    update=extend_schema(
        summary="Actualizar dirección",
        description="Actualiza completamente la información de una dirección",
        tags=["addresses"]
    ),
    partial_update=extend_schema(
        summary="Actualizar dirección parcialmente",
        description="Actualiza parcialmente la información de una dirección",
        tags=["addresses"]
    ),
    destroy=extend_schema(
        summary="Eliminar dirección",
        description="Elimina una dirección del sistema",
        tags=["addresses"]
    ),
)
class AddressViewSet(viewsets.ModelViewSet):
    """
    ViewSet para gestionar direcciones.
    
    Proporciona operaciones CRUD completas para direcciones incluyendo:
    - Listado de direcciones
    - Creación de nuevas direcciones
    - Consulta de direcciones específicas
    - Actualización de información de direcciones
    - Eliminación de direcciones
    """
    queryset = Address.objects.all()
    serializer_class = AddressSerializer
    permission_classes = [permissions.IsAuthenticated]


@extend_schema_view(
    list=extend_schema(
        summary="Listar personas físicas",
        description="Obtiene una lista paginada de todas las personas físicas (Parties)",
        tags=["parties"]
    ),
    create=extend_schema(
        summary="Crear persona física",
        description="Crea una nueva persona física en el sistema",
        tags=["parties"]
    ),
    retrieve=extend_schema(
        summary="Obtener persona física",
        description="Obtiene los detalles de una persona física específica por su ID",
        tags=["parties"]
    ),
    update=extend_schema(
        summary="Actualizar persona física",
        description="Actualiza completamente la información de una persona física",
        tags=["parties"]
    ),
    partial_update=extend_schema(
        summary="Actualizar persona física parcialmente",
        description="Actualiza parcialmente la información de una persona física",
        tags=["parties"]
    ),
    destroy=extend_schema(
        summary="Eliminar persona física",
        description="Elimina una persona física del sistema",
        tags=["parties"]
    ),
)
class PartyViewSet(viewsets.ModelViewSet):
    """
    ViewSet para gestionar personas físicas (Parties).
    
    Proporciona operaciones CRUD completas para personas físicas incluyendo:
    - Listado de personas físicas
    - Creación de nuevas personas físicas
    - Consulta de personas físicas específicas
    - Actualización de información de personas físicas
    - Eliminación de personas físicas
    """
    queryset = Party.objects.all()
    serializer_class = PartySerializer
    permission_classes = [permissions.IsAuthenticated]


@extend_schema_view(
    list=extend_schema(
        summary="Listar empresas",
        description="Obtiene una lista paginada de todas las empresas",
        tags=["companies"]
    ),
    create=extend_schema(
        summary="Crear empresa",
        description="Crea una nueva empresa en el sistema junto con su información de Party",
        tags=["companies"]
    ),
    retrieve=extend_schema(
        summary="Obtener empresa",
        description="Obtiene los detalles de una empresa específica por su ID",
        tags=["companies"]
    ),
    update=extend_schema(
        summary="Actualizar empresa",
        description="Actualiza completamente la información de una empresa y su Party asociado",
        tags=["companies"]
    ),
    partial_update=extend_schema(
        summary="Actualizar empresa parcialmente",
        description="Actualiza parcialmente la información de una empresa y su Party asociado",
        tags=["companies"]
    ),
    destroy=extend_schema(
        summary="Eliminar empresa",
        description="Elimina una empresa del sistema",
        tags=["companies"]
    ),
)
class CompanyViewSet(viewsets.ModelViewSet):
    """
    ViewSet para gestionar empresas.
    
    Proporciona operaciones CRUD completas para empresas incluyendo:
    - Listado de empresas
    - Creación de nuevas empresas con su Party asociado
    - Consulta de empresas específicas
    - Actualización de información de empresas y su Party asociado
    - Eliminación de empresas
    
    Las empresas tienen una relación con Party que contiene la información legal.
    """
    queryset = Company.objects.all()
    permission_classes = [permissions.IsAuthenticated]

    def get_serializer_class(self):
        if self.action == 'list':
            return CompanyListSerializer
        return CompanySerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            company = serializer.save()
            return Response(
                CompanyListSerializer(company).data,
                status=status.HTTP_201_CREATED
            )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def update(self, request, *args, **kwargs):
        partial = kwargs.pop('partial', False)
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=partial)
        if serializer.is_valid():
            company = serializer.save()
            return Response(CompanyListSerializer(company).data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def retrieve(self, request, *args, **kwargs):
        instance = self.get_object()
        serializer = CompanyListSerializer(instance)
        return Response(serializer.data)

    @extend_schema(
        summary="Obtener detalles del Party de la empresa",
        description="Obtiene la información detallada del Party asociado a una empresa específica",
        tags=["companies"]
    )
    @action(detail=True, methods=['get'])
    def party_details(self, request, pk=None):
        """
        Endpoint personalizado para obtener los detalles del Party asociado a una empresa.
        
        Retorna la información completa del Party (persona física) que está asociado
        a la empresa especificada por el ID.
        """
        company = self.get_object()
        party_serializer = PartySerializer(company.party)
        return Response(party_serializer.data)


@extend_schema_view(
    list=extend_schema(
        summary="Listar atributos",
        description="Obtiene una lista paginada de todos los atributos",
        tags=["attributes"]
    ),
    create=extend_schema(
        summary="Crear atributo",
        description="Crea un nuevo atributo en el sistema",
        tags=["attributes"]
    ),
    retrieve=extend_schema(
        summary="Obtener atributo",
        description="Obtiene los detalles de un atributo específico por su ID",
        tags=["attributes"]
    ),
    update=extend_schema(
        summary="Actualizar atributo",
        description="Actualiza completamente la información de un atributo",
        tags=["attributes"]
    ),
    partial_update=extend_schema(
        summary="Actualizar atributo parcialmente",
        description="Actualiza parcialmente la información de un atributo",
        tags=["attributes"]
    ),
    destroy=extend_schema(
        summary="Eliminar atributo",
        description="Elimina un atributo del sistema",
        tags=["attributes"]
    ),
)
class AttributeViewSet(viewsets.ModelViewSet):
    """
    ViewSet para gestionar atributos dinámicos.
    
    Proporciona operaciones CRUD completas para atributos incluyendo:
    - Listado de atributos
    - Creación de nuevos atributos
    - Consulta de atributos específicos
    - Actualización de información de atributos
    - Eliminación de atributos
    
    Los atributos pueden ser asociados a diferentes entidades del sistema.
    """
    queryset = Attribute.objects.all()
    serializer_class = AttributeSerializer
    permission_classes = [permissions.IsAuthenticated]


class LoginView(APIView):
    """
    Vista para autenticación de usuarios con JWT.
    
    Permite a los usuarios autenticarse con username/email y contraseña,
    retornando tokens JWT para acceso a la API.
    """
    permission_classes = [AllowAny]
    serializer_class = LoginSerializer

    @extend_schema(
        summary="Iniciar sesión",
        description="Autentica un usuario con username/email y contraseña, retornando tokens JWT",
        request=LoginSerializer,
        responses={
            200: {
                'description': 'Autenticación exitosa',
                'type': 'object',
                'properties': {
                    'access': {'type': 'string', 'description': 'Token de acceso JWT'},
                    'refresh': {'type': 'string', 'description': 'Token de refresh JWT'},
                    'user': {
                        'type': 'object',
                        'properties': {
                            'id': {'type': 'integer'},
                            'username': {'type': 'string'},
                            'email': {'type': 'string'},
                            'first_name': {'type': 'string'},
                            'last_name': {'type': 'string'}
                        }
                    }
                }
            },
            400: {'description': 'Credenciales inválidas'},
            401: {'description': 'Usuario desactivado'}
        },
        examples=[
            OpenApiExample(
                'Login Exitoso',
                value={
                    'access': 'eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...',
                    'refresh': 'eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...',
                    'user': {
                        'id': 1,
                        'username': 'usuario_ejemplo',
                        'email': 'usuario@ejemplo.com',
                        'first_name': 'Usuario',
                        'last_name': 'Ejemplo'
                    }
                },
                response_only=True,
                status_codes=['200']
            ),
            OpenApiExample(
                'Credenciales Inválidas',
                value={
                    'detail': 'Credenciales inválidas. Verifica tu usuario/email y contraseña.'
                },
                response_only=True,
                status_codes=['400']
            )
        ],
        tags=["authentication"]
    )
    def post(self, request):
        serializer = LoginSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.validated_data['user']
            tokens = serializer.validated_data['tokens']
            
            return Response({
                'access': tokens['access'],
                'refresh': tokens['refresh'],
                'user': {
                    'id': user.id,
                    'username': user.username,
                    'email': user.email,
                    'first_name': user.first_name,
                    'last_name': user.last_name
                }
            }, status=status.HTTP_200_OK)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class RegisterView(APIView):
    """
    Vista para registro de nuevos usuarios.
    
    Permite crear nuevos usuarios con validación de contraseña
    y generación automática de tokens JWT.
    """
    permission_classes = [AllowAny]
    serializer_class = RegisterSerializer

    @extend_schema(
        summary="Registrar usuario",
        description="Crea un nuevo usuario con validación de contraseña y retorna tokens JWT",
        request=RegisterSerializer,
        responses={
            201: {
                'description': 'Usuario creado exitosamente',
                'type': 'object',
                'properties': {
                    'access': {'type': 'string', 'description': 'Token de acceso JWT'},
                    'refresh': {'type': 'string', 'description': 'Token de refresh JWT'},
                    'user': {
                        'type': 'object',
                        'properties': {
                            'id': {'type': 'integer'},
                            'username': {'type': 'string'},
                            'email': {'type': 'string'},
                            'first_name': {'type': 'string'},
                            'last_name': {'type': 'string'}
                        }
                    }
                }
            },
            400: {'description': 'Datos inválidos o usuario ya existe'}
        },
        examples=[
            OpenApiExample(
                'Registro Exitoso',
                value={
                    'access': 'eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...',
                    'refresh': 'eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...',
                    'user': {
                        'id': 2,
                        'username': 'nuevo_usuario',
                        'email': 'nuevo@ejemplo.com',
                        'first_name': 'Nuevo',
                        'last_name': 'Usuario'
                    }
                },
                response_only=True,
                status_codes=['201']
            )
        ],
        tags=["authentication"]
    )
    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save()
            
            return Response({
                'access': user.tokens['access'],
                'refresh': user.tokens['refresh'],
                'user': {
                    'id': user.id,
                    'username': user.username,
                    'email': user.email,
                    'first_name': user.first_name,
                    'last_name': user.last_name
                }
            }, status=status.HTTP_201_CREATED)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class PasswordChangeView(APIView):
    """
    Vista para cambio de contraseña.
    
    Permite a los usuarios autenticados cambiar su contraseña
    proporcionando la contraseña actual y la nueva.
    """
    permission_classes = [IsAuthenticated]
    serializer_class = PasswordChangeSerializer

    @extend_schema(
        summary="Cambiar contraseña",
        description="Permite a un usuario autenticado cambiar su contraseña",
        request=PasswordChangeSerializer,
        responses={
            200: {'description': 'Contraseña cambiada exitosamente'},
            400: {'description': 'Datos inválidos o contraseña actual incorrecta'}
        },
        examples=[
            OpenApiExample(
                'Cambio Exitoso',
                value={'detail': 'Contraseña cambiada exitosamente'},
                response_only=True,
                status_codes=['200']
            )
        ],
        tags=["authentication"]
    )
    def post(self, request):
        serializer = PasswordChangeSerializer(data=request.data, context={'request': request})
        if serializer.is_valid():
            user = request.user
            user.set_password(serializer.validated_data['new_password'])
            user.save()
            
            return Response({
                'detail': 'Contraseña cambiada exitosamente'
            }, status=status.HTTP_200_OK)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class UserProfileView(APIView):
    """
    Vista para gestión del perfil de usuario.
    
    Permite a los usuarios ver y actualizar su información de perfil
    sin incluir campos sensibles como contraseña.
    """
    permission_classes = [IsAuthenticated]
    serializer_class = UserProfileSerializer

    @extend_schema(
        summary="Obtener perfil de usuario",
        description="Retorna la información del perfil del usuario autenticado",
        responses={
            200: UserProfileSerializer,
            401: {'description': 'No autenticado'}
        },
        tags=["authentication"]
    )
    def get(self, request):
        serializer = UserProfileSerializer(request.user)
        return Response(serializer.data, status=status.HTTP_200_OK)

    @extend_schema(
        summary="Actualizar perfil de usuario",
        description="Permite al usuario autenticado actualizar su información de perfil",
        request=UserProfileSerializer,
        responses={
            200: UserProfileSerializer,
            400: {'description': 'Datos inválidos'},
            401: {'description': 'No autenticado'}
        },
        tags=["authentication"]
    )
    def put(self, request):
        serializer = UserProfileSerializer(request.user, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class CustomTokenRefreshView(TokenRefreshView):
    """
    Vista personalizada para renovar tokens JWT.
    
    Extiende la funcionalidad estándar de TokenRefreshView
    con documentación mejorada.
    """
    
    @extend_schema(
        summary="Renovar token de acceso",
        description="Renueva el token de acceso usando el token de refresh",
        request=RefreshTokenSerializer,
        responses={
            200: {
                'description': 'Token renovado exitosamente',
                'type': 'object',
                'properties': {
                    'access': {'type': 'string', 'description': 'Nuevo token de acceso JWT'}
                }
            },
            401: {'description': 'Token de refresh inválido o expirado'}
        },
        examples=[
            OpenApiExample(
                'Renovación Exitosa',
                value={'access': 'eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...'},
                response_only=True,
                status_codes=['200']
            )
        ],
        tags=["authentication"]
    )
    def post(self, request, *args, **kwargs):
        return super().post(request, *args, **kwargs)


