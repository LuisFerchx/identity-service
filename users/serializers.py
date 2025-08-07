from rest_framework import serializers
from drf_spectacular.utils import extend_schema_serializer, OpenApiExample
from django.contrib.auth import authenticate
from django.contrib.auth.password_validation import validate_password
from rest_framework_simplejwt.tokens import RefreshToken
from .models import Party, Company, User, Address, Attribute


@extend_schema_serializer(
    examples=[
        OpenApiExample(
            'Party Example',
            value={
                'code': 'P001',
                'first_name': 'Juan',
                'last_name': 'Pérez',
                'document_type': 'DNI',
                'document_number': '12345678',
                'date_of_birth': '1990-01-01',
                'place_of_birth': 'Madrid',
                'nationality': 'ES',
                'gender': 'M',
                'marital_status': 'SINGLE',
                'type': 'INDIVIDUAL',
                'origin': 'INTERNAL'
            }
        )
    ]
)
class PartySerializer(serializers.ModelSerializer):
    """
    Serializer para gestionar entidades de tipo Party (personas físicas).
    
    Permite crear, actualizar y consultar información de personas físicas
    incluyendo datos personales, documentos de identidad y información demográfica.
    """
    
    class Meta:
        model = Party
        fields = [
            'id', 'code', 'first_name', 'last_name', 'document_type',
            'document_number', 'date_of_birth', 'place_of_birth',
            'nationality', 'gender', 'marital_status', 'type', 'origin'
        ]
        extra_kwargs = {
            'code': {'help_text': 'Código único identificador de la persona'},
            'first_name': {'help_text': 'Nombre de la persona'},
            'last_name': {'help_text': 'Apellidos de la persona'},
            'document_type': {'help_text': 'Tipo de documento de identidad (DNI, PASSPORT, etc.)'},
            'document_number': {'help_text': 'Número del documento de identidad'},
            'date_of_birth': {'help_text': 'Fecha de nacimiento en formato YYYY-MM-DD'},
            'place_of_birth': {'help_text': 'Lugar de nacimiento'},
            'nationality': {'help_text': 'Nacionalidad (código ISO de país)'},
            'gender': {'help_text': 'Género (M: Masculino, F: Femenino, O: Otro)'},
            'marital_status': {'help_text': 'Estado civil'},
            'type': {'help_text': 'Tipo de entidad (INDIVIDUAL, COMPANY)'},
            'origin': {'help_text': 'Origen de los datos (INTERNAL, EXTERNAL)'}
        }


@extend_schema_serializer(
    examples=[
        OpenApiExample(
            'Company Example',
            value={
                'name': 'Empresa Ejemplo S.L.',
                'party': {
                    'code': 'C001',
                    'first_name': '',
                    'last_name': '',
                    'document_type': 'CIF',
                    'document_number': 'B12345678',
                    'date_of_birth': None,
                    'place_of_birth': '',
                    'nationality': 'ES',
                    'gender': '',
                    'marital_status': '',
                    'type': 'COMPANY',
                    'origin': 'INTERNAL'
                }
            }
        )
    ]
)
class CompanySerializer(serializers.ModelSerializer):
    """
    Serializer para gestionar empresas.
    
    Permite crear y actualizar empresas junto con su información de Party asociada.
    Las empresas tienen una relación con Party que contiene la información legal.
    """
    
    party = PartySerializer()

    class Meta:
        model = Company
        fields = ['id', 'name', 'party']
        extra_kwargs = {
            'name': {'help_text': 'Nombre de la empresa'},
            'party': {'help_text': 'Información de Party asociada a la empresa'}
        }

    def create(self, validated_data):
        party_data = validated_data.pop('party')
        party = Party.objects.create(**party_data)
        company = Company.objects.create(party=party, **validated_data)
        return company

    def update(self, instance, validated_data):
        party_data = validated_data.pop('party', None)
        
        # Update company fields
        instance.name = validated_data.get('name', instance.name)
        
        # Update party fields if provided
        if party_data:
            party = instance.party
            for attr, value in party_data.items():
                setattr(party, attr, value)
            party.save()
        
        instance.save()
        return instance


class CompanyListSerializer(serializers.ModelSerializer):
    """
    Serializer para listar empresas (solo lectura).
    
    Versión simplificada del CompanySerializer utilizada para operaciones de listado
    que incluye la información básica de la empresa y su Party asociado.
    """
    
    party = PartySerializer(read_only=True)

    class Meta:
        model = Company
        fields = ['id', 'name', 'party']


@extend_schema_serializer(
    examples=[
        OpenApiExample(
            'User Example',
            value={
                'username': 'usuario_ejemplo',
                'email': 'usuario@ejemplo.com',
                'first_name': 'Usuario',
                'last_name': 'Ejemplo',
                'is_active': True,
                'is_staff': False
            }
        )
    ]
)
class UserSerializer(serializers.ModelSerializer):
    """
    Serializer para gestionar usuarios del sistema.
    
    Permite crear, actualizar y consultar información de usuarios incluyendo
    credenciales, información personal y permisos del sistema.
    """
    
    class Meta:
        model = User
        fields = '__all__'
        extra_kwargs = {
            'password': {'write_only': True, 'help_text': 'Contraseña del usuario (solo escritura)'},
            'username': {'help_text': 'Nombre de usuario único'},
            'email': {'help_text': 'Correo electrónico del usuario'},
            'first_name': {'help_text': 'Nombre del usuario'},
            'last_name': {'help_text': 'Apellidos del usuario'},
            'is_active': {'help_text': 'Indica si el usuario está activo'},
            'is_staff': {'help_text': 'Indica si el usuario es staff'},
            'date_joined': {'read_only': True, 'help_text': 'Fecha de registro (solo lectura)'}
        }


class LoginSerializer(serializers.Serializer):
    """
    Serializer para autenticación de usuarios.
    
    Permite a los usuarios autenticarse con username/email y contraseña,
    retornando tokens JWT para acceso a la API.
    """
    
    username = serializers.CharField(
        max_length=150,
        help_text="Nombre de usuario o email del usuario"
    )
    password = serializers.CharField(
        max_length=128,
        write_only=True,
        help_text="Contraseña del usuario"
    )

    def validate(self, attrs):
        username = attrs.get('username')
        password = attrs.get('password')

        if username and password:
            # Intentar autenticar con username
            user = authenticate(username=username, password=password)
            
            # Si no funciona, intentar con email
            if not user:
                try:
                    user_obj = User.objects.get(email=username)
                    user = authenticate(username=user_obj.username, password=password)
                except User.DoesNotExist:
                    pass

            if not user:
                raise serializers.ValidationError(
                    'Credenciales inválidas. Verifica tu usuario/email y contraseña.'
                )
            
            if not user.is_active:
                raise serializers.ValidationError(
                    'Tu cuenta está desactivada. Contacta al administrador.'
                )

            # Generar tokens JWT
            refresh = RefreshToken.for_user(user)
            
            attrs['user'] = user
            attrs['tokens'] = {
                'access': str(refresh.access_token),
                'refresh': str(refresh),
            }
            
            return attrs
        else:
            raise serializers.ValidationError(
                'Debes proporcionar tanto usuario/email como contraseña.'
            )


class RegisterSerializer(serializers.ModelSerializer):
    """
    Serializer para registro de nuevos usuarios.
    
    Permite crear nuevos usuarios con validación de contraseña
    y generación automática de tokens JWT.
    """
    
    password = serializers.CharField(
        write_only=True,
        required=True,
        validators=[validate_password],
        help_text="Contraseña del usuario (debe cumplir con las políticas de seguridad)"
    )
    password2 = serializers.CharField(
        write_only=True,
        required=True,
        help_text="Confirmación de la contraseña"
    )
    email = serializers.EmailField(
        required=True,
        help_text="Correo electrónico del usuario"
    )

    class Meta:
        model = User
        fields = [
            'username', 'email', 'password', 'password2',
            'first_name', 'last_name', 'is_active'
        ]
        extra_kwargs = {
            'first_name': {'required': True, 'help_text': 'Nombre del usuario'},
            'last_name': {'required': True, 'help_text': 'Apellidos del usuario'},
            'is_active': {'default': True, 'help_text': 'Indica si el usuario está activo'}
        }

    def validate(self, attrs):
        if attrs['password'] != attrs['password2']:
            raise serializers.ValidationError(
                "Las contraseñas no coinciden."
            )
        return attrs

    def validate_email(self, value):
        if User.objects.filter(email=value).exists():
            raise serializers.ValidationError(
                "Ya existe un usuario con este email."
            )
        return value

    def validate_username(self, value):
        if User.objects.filter(username=value).exists():
            raise serializers.ValidationError(
                "Ya existe un usuario con este nombre de usuario."
            )
        return value

    def create(self, validated_data):
        validated_data.pop('password2')
        user = User.objects.create_user(**validated_data)
        
        # Generar tokens JWT para el nuevo usuario
        refresh = RefreshToken.for_user(user)
        user.tokens = {
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }
        
        return user


class PasswordChangeSerializer(serializers.Serializer):
    """
    Serializer para cambio de contraseña.
    
    Permite a los usuarios autenticados cambiar su contraseña
    proporcionando la contraseña actual y la nueva.
    """
    
    old_password = serializers.CharField(
        required=True,
        help_text="Contraseña actual del usuario"
    )
    new_password = serializers.CharField(
        required=True,
        validators=[validate_password],
        help_text="Nueva contraseña (debe cumplir con las políticas de seguridad)"
    )
    new_password2 = serializers.CharField(
        required=True,
        help_text="Confirmación de la nueva contraseña"
    )

    def validate(self, attrs):
        if attrs['new_password'] != attrs['new_password2']:
            raise serializers.ValidationError(
                "Las nuevas contraseñas no coinciden."
            )
        return attrs

    def validate_old_password(self, value):
        user = self.context['request'].user
        if not user.check_password(value):
            raise serializers.ValidationError(
                "La contraseña actual es incorrecta."
            )
        return value


class UserProfileSerializer(serializers.ModelSerializer):
    """
    Serializer para perfil de usuario.
    
    Permite a los usuarios ver y actualizar su información de perfil
    sin incluir campos sensibles como contraseña.
    """
    
    class Meta:
        model = User
        fields = [
            'id', 'username', 'email', 'first_name', 'last_name',
            'is_active', 'date_joined', 'last_login'
        ]
        read_only_fields = ['id', 'username', 'date_joined', 'last_login']
        extra_kwargs = {
            'email': {'help_text': 'Correo electrónico del usuario'},
            'first_name': {'help_text': 'Nombre del usuario'},
            'last_name': {'help_text': 'Apellidos del usuario'},
            'is_active': {'help_text': 'Indica si el usuario está activo'},
            'date_joined': {'help_text': 'Fecha de registro (solo lectura)'},
            'last_login': {'help_text': 'Último acceso (solo lectura)'}
        }


class RefreshTokenSerializer(serializers.Serializer):
    """
    Serializer para renovar tokens JWT.
    
    Permite renovar el token de acceso usando el token de refresh.
    """
    
    refresh = serializers.CharField(
        help_text="Token de refresh para renovar el token de acceso"
    )


@extend_schema_serializer(
    examples=[
        OpenApiExample(
            'Address Example',
            value={
                'street': 'Calle Mayor 123',
                'city': 'Madrid',
                'state': 'Madrid',
                'postal_code': '28001',
                'country': 'ES',
                'address_type': 'HOME'
            }
        )
    ]
)
class AddressSerializer(serializers.ModelSerializer):
    """
    Serializer para gestionar direcciones.
    
    Permite crear, actualizar y consultar información de direcciones
    incluyendo datos de ubicación y tipo de dirección.
    """
    
    class Meta:
        model = Address
        fields = '__all__'
        extra_kwargs = {
            'street': {'help_text': 'Calle y número de la dirección'},
            'city': {'help_text': 'Ciudad'},
            'state': {'help_text': 'Estado o provincia'},
            'postal_code': {'help_text': 'Código postal'},
            'country': {'help_text': 'País (código ISO)'},
            'address_type': {'help_text': 'Tipo de dirección (HOME, WORK, OTHER)'}
        }


@extend_schema_serializer(
    examples=[
        OpenApiExample(
            'Attribute Example',
            value={
                'name': 'preference_language',
                'value': 'es',
                'attribute_type': 'USER_PREFERENCE'
            }
        )
    ]
)
class AttributeSerializer(serializers.ModelSerializer):
    """
    Serializer para gestionar atributos dinámicos.
    
    Permite crear, actualizar y consultar atributos personalizados
    que pueden ser asociados a diferentes entidades del sistema.
    """
    
    class Meta:
        model = Attribute
        fields = '__all__'
        extra_kwargs = {
            'name': {'help_text': 'Nombre del atributo'},
            'value': {'help_text': 'Valor del atributo'},
            'attribute_type': {'help_text': 'Tipo de atributo (USER_PREFERENCE, SYSTEM, CUSTOM)'}
        }
