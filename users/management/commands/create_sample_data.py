from django.core.management.base import BaseCommand
from django.db import transaction
from users.models import Company, Party, Country, State


class Command(BaseCommand):
    help = 'Crea datos de muestra (compañías, países, estados) para testing'

    def add_arguments(self, parser):
        parser.add_argument(
            '--noinput',
            '--no-input',
            action='store_true',
            help='No solicitar confirmación',
        )

    def handle(self, *args, **options):
        noinput = options['noinput']
        
        if not noinput:
            confirm = input('¿Deseas crear datos de muestra? (y/N): ')
            if confirm.lower() != 'y':
                self.stdout.write('Operación cancelada')
                return

        try:
            with transaction.atomic():
                self.create_sample_data()
                
            self.stdout.write(
                self.style.SUCCESS('Datos de muestra creados exitosamente')
            )
            
        except Exception as e:
            self.stdout.write(
                self.style.ERROR(f'Error creando datos de muestra: {str(e)}')
            )

    def create_sample_data(self):
        """Crea datos de muestra para testing"""
        
        # Crear países
        self.stdout.write('Creando países...')
        spain, created = Country.objects.get_or_create(
            code='ES',
            defaults={'name': 'España'}
        )
        if created:
            self.stdout.write(f'  ✅ País creado: {spain.name}')
        
        mexico, created = Country.objects.get_or_create(
            code='MX',
            defaults={'name': 'México'}
        )
        if created:
            self.stdout.write(f'  ✅ País creado: {mexico.name}')
        
        argentina, created = Country.objects.get_or_create(
            code='AR',
            defaults={'name': 'Argentina'}
        )
        if created:
            self.stdout.write(f'  ✅ País creado: {argentina.name}')

        # Crear estados
        self.stdout.write('Creando estados...')
        madrid, created = State.objects.get_or_create(
            code='MAD',
            country=spain,
            defaults={'name': 'Madrid'}
        )
        if created:
            self.stdout.write(f'  ✅ Estado creado: {madrid.name} ({madrid.country.name})')
        
        cdmx, created = State.objects.get_or_create(
            code='CDMX',
            country=mexico,
            defaults={'name': 'Ciudad de México'}
        )
        if created:
            self.stdout.write(f'  ✅ Estado creado: {cdmx.name} ({cdmx.country.name})')
        
        bsas, created = State.objects.get_or_create(
            code='BSAS',
            country=argentina,
            defaults={'name': 'Buenos Aires'}
        )
        if created:
            self.stdout.write(f'  ✅ Estado creado: {bsas.name} ({bsas.country.name})')

        # Crear parties para las compañías
        self.stdout.write('Creando parties para compañías...')
        
        # Party para Empresa Ejemplo S.L.
        party1, created = Party.objects.get_or_create(
            code='C001',
            defaults={
                'document_type': 'cif',
                'document_number': 'B12345678',
                'nationality': 'ES',
                'type': 'COMPANY',
                'origin': 'INTERNAL'
            }
        )
        if created:
            self.stdout.write(f'  ✅ Party creado: {party1.code}')
        
        # Party para Tech Solutions Inc.
        party2, created = Party.objects.get_or_create(
            code='C002',
            defaults={
                'document_type': 'other',
                'document_number': 'TECH001',
                'nationality': 'MX',
                'type': 'COMPANY',
                'origin': 'INTERNAL'
            }
        )
        if created:
            self.stdout.write(f'  ✅ Party creado: {party2.code}')
        
        # Party para Innovación Digital S.A.
        party3, created = Party.objects.get_or_create(
            code='C003',
            defaults={
                'document_type': 'other',
                'document_number': 'INNOV001',
                'nationality': 'AR',
                'type': 'COMPANY',
                'origin': 'INTERNAL'
            }
        )
        if created:
            self.stdout.write(f'  ✅ Party creado: {party3.code}')

        # Crear compañías
        self.stdout.write('Creando compañías...')
        
        company1, created = Company.objects.get_or_create(
            name='Empresa Ejemplo S.L.',
            defaults={'party': party1}
        )
        if created:
            self.stdout.write(f'  ✅ Compañía creada: {company1.name}')
        
        company2, created = Company.objects.get_or_create(
            name='Tech Solutions Inc.',
            defaults={'party': party2}
        )
        if created:
            self.stdout.write(f'  ✅ Compañía creada: {company2.name}')
        
        company3, created = Company.objects.get_or_create(
            name='Innovación Digital S.A.',
            defaults={'party': party3}
        )
        if created:
            self.stdout.write(f'  ✅ Compañía creada: {company3.name}')

        # Mostrar resumen
        self.stdout.write('\n📊 Resumen de datos creados:')
        self.stdout.write(f'  • Países: {Country.objects.count()}')
        self.stdout.write(f'  • Estados: {State.objects.count()}')
        self.stdout.write(f'  • Parties: {Party.objects.count()}')
        self.stdout.write(f'  • Compañías: {Company.objects.count()}')
        
        self.stdout.write('\n🏢 Compañías disponibles:')
        for company in Company.objects.all():
            self.stdout.write(f'  • {company.name} (ID: {company.id})') 