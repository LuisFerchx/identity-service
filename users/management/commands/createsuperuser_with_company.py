from django.core.management.base import BaseCommand, CommandError
from django.contrib.auth import get_user_model
from django.db import transaction
from users.models import Company, Party
from django.core.validators import validate_email
from django.core.exceptions import ValidationError

User = get_user_model()


class Command(BaseCommand):
    help = 'Crea un superusuario con opción de seleccionar compañía'

    def add_arguments(self, parser):
        parser.add_argument(
            '--username',
            help='Nombre de usuario del superusuario',
        )
        parser.add_argument(
            '--email',
            help='Email del superusuario',
        )
        parser.add_argument(
            '--company',
            type=int,
            help='ID de la compañía para asignar al superusuario',
        )
        parser.add_argument(
            '--noinput',
            '--no-input',
            action='store_true',
            help='No solicitar entrada interactiva',
        )

    def handle(self, *args, **options):
        username = options['username']
        email = options['email']
        company_id = options['company']
        noinput = options['noinput']

        self.stdout.write(
            self.style.SUCCESS('🚀 Creando superusuario con selección de compañía...')
        )

        # Solicitar datos si no se proporcionan
        if not username:
            if noinput:
                raise CommandError('El nombre de usuario es requerido')
            username = self.get_input_data('Nombre de usuario')

        if not email:
            if noinput:
                raise CommandError('El email es requerido')
            email = self.get_input_data('Email')

        # Validar email
        try:
            validate_email(email)
        except ValidationError:
            raise CommandError('Email inválido')

        # Verificar si el usuario ya existe
        if User.objects.filter(username=username).exists():
            raise CommandError(f'El usuario "{username}" ya existe')

        if User.objects.filter(email=email).exists():
            raise CommandError(f'El email "{email}" ya está en uso')

        # Solicitar contraseña
        password = self.get_password()

        # Seleccionar compañía
        company = None
        if company_id is not None:
            try:
                company = Company.objects.get(id=company_id)
                self.stdout.write(f'✅ Compañía seleccionada: {company.name} (ID: {company.id})')
            except Company.DoesNotExist:
                raise CommandError(f'La compañía con ID {company_id} no existe')
        else:
            company = self.select_company(noinput)

        # Crear party para el usuario si no existe
        party = self.create_user_party(username, email)
        self.stdout.write(f'Party creado???: (ID: {party.id})')

        # Crear el superusuario
        try:
            with transaction.atomic():
                user = User.objects.create_superuser(
                    username=username,
                    email=email,
                    password=password,
                    party=party,
                    company_id=1
                )
                print("osea aqui si viene pero?")
                self.stdout.write(
                    self.style.SUCCESS(
                        f'✅ Superusuario "{username}" creado exitosamente'
                    )
                )
                
                self.stdout.write(f'📋 Party creado: {party.code}')
                
                if company:
                    self.stdout.write(
                        f'🏢 Asignado a la compañía: {company.name}'
                    )
                else:
                    self.stdout.write(
                        self.style.WARNING(
                            '⚠️  No se asignó ninguna compañía'
                        )
                    )
                
        except Exception as e:
            raise CommandError(f'Error creando superusuario: {str(e)}')

    def get_input_data(self, field_name):
        """Solicita datos al usuario de forma interactiva"""
        while True:
            value = input(f'{field_name}: ').strip()
            if value:
                return value
            self.stdout.write(
                self.style.ERROR(f'{field_name} no puede estar vacío')
            )

    def get_password(self):
        """Solicita y valida la contraseña"""
        while True:
            password = input('Contraseña: ')
            if not password:
                self.stdout.write(
                    self.style.ERROR('La contraseña no puede estar vacía')
                )
                continue
            
            password2 = input('Contraseña (confirmación): ')
            if password != password2:
                self.stdout.write(
                    self.style.ERROR('Las contraseñas no coinciden')
                )
                continue
            
            return password

    def select_company(self, noinput=False):
        """Permite seleccionar una compañía de la lista"""
        companies = Company.objects.all().order_by('name')
        
        if not companies.exists():
            self.stdout.write(
                self.style.WARNING(
                    '⚠️  No hay compañías disponibles en el sistema'
                )
            )
            return None

        if noinput:
            # En modo no interactivo, usar la primera compañía disponible
            return companies.first()

        self.stdout.write('\n🏢 Compañías disponibles:')
        for i, company in enumerate(companies, 1):
            self.stdout.write(f'{i}. {company.name} (ID: {company.id})')
        
        self.stdout.write('0. No asignar compañía')
        
        while True:
            try:
                choice = input('\nSelecciona una compañía (0-{}): '.format(len(companies)))
                choice = int(choice)
                
                if choice == 0:
                    return None
                elif 1 <= choice <= len(companies):
                    selected_company = companies[choice - 1]
                    self.stdout.write(f'✅ Compañía seleccionada: {selected_company.name}')
                    return selected_company
                else:
                    self.stdout.write(
                        self.style.ERROR('❌ Opción inválida')
                    )
            except ValueError:
                self.stdout.write(
                    self.style.ERROR('❌ Por favor ingresa un número válido')
                )

    def create_user_party(self, username, email):
        """Crea un party para el usuario"""
        # Generar código único para el party
        party_code = f'USER_{username.upper()}'
        
        # Verificar si el código ya existe
        counter = 1
        original_code = party_code
        while Party.objects.filter(code=party_code).exists():
            party_code = f'{original_code}_{counter}'
            counter += 1
        
        # Crear party para el usuario
        party = Party.objects.create(
            code=party_code,
            first_name=username,
            last_name='',
            document_type='other',
            document_number=f'USER_{username}',
            nationality='ES',
            type='INDIVIDUAL',
            origin='INTERNAL'
        )
        
        return party 