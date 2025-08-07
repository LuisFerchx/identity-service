from django.db import models
from django.contrib.auth.models import AbstractUser


class BaseModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class Country(models.Model):
    name = models.CharField(max_length=100)
    code = models.CharField(max_length=3, unique=True)

    class Meta:
        db_table = 'country'
        verbose_name_plural = 'Countries'

    def __str__(self):
        return self.name


class State(models.Model):
    name = models.CharField(max_length=100)
    code = models.CharField(max_length=10)
    country = models.ForeignKey(Country, on_delete=models.CASCADE)

    class Meta:
        db_table = 'state'
        unique_together = ['code', 'country']

    def __str__(self):
        return self.name


class Party(models.Model):
    code = models.CharField(max_length=50, unique=True, blank=True)
    first_name = models.CharField(
        max_length=255, blank=True, null=True)  # Primer Nombre
    # middle_name = models.CharField(
    #     max_length=255, blank=True)  # Segundo Nombre
    last_name = models.CharField(
        max_length=255, blank=True, null=True)  # Primer Apellido
    # second_last_name = models.CharField(
    #     max_length=255, blank=True)  # Segundo Apellido
    document_type = models.CharField(choices=[
        ('passport', 'Pasaporte'),
        ('dni', 'DNI'),
        ('ci', 'Cédula de Identidad'),
        ('ruc', 'RUC'),
        ('other', 'Otro')
    ],
        max_length=50, blank=True)  # Tipo Documento
    document_number = models.CharField(
        max_length=50, blank=True)  # Nro Documento
    date_of_birth = models.DateField(null=True, blank=True)  # Fecha Nacimiento
    place_of_birth = models.CharField(
        max_length=255, blank=True)  # Lugar Nacimiento
    nationality = models.CharField(max_length=100, blank=True)  # Nacionalidad
    gender = models.CharField(max_length=20, blank=True)  # Genero
    marital_status = models.CharField(
        max_length=50, blank=True)  # Estado Civil
    type = models.CharField(max_length=50, blank=True)  # Tipo Persona
    origin = models.CharField(
        max_length=100, blank=True)  # Origen Persona

    class Meta:
        db_table = 'party'


class Company(models.Model):
    name = models.CharField(max_length=255)
    party = models.ForeignKey(
        Party, on_delete=models.DO_NOTHING)

    class Meta:
        db_table = 'company'


class Address(models.Model):
    address_type = models.CharField(max_length=20, choices=[
        ('home', 'Casa'),
        ('work', 'Trabajo'),
        ('billing', 'Envíos')
    ], default='home')
    description = models.TextField(blank=True)
    country = models.ForeignKey(
        Country, on_delete=models.SET_NULL, null=True, blank=True)
    state = models.ForeignKey(
        State, on_delete=models.SET_NULL, null=True, blank=True)  # Provincia
    city = models.CharField(max_length=50, blank=True)
    zip_code = models.CharField(max_length=10, blank=True)
    party = models.ForeignKey(
        Party, on_delete=models.DO_NOTHING)

    class Meta:
        db_table = 'address'


class User(AbstractUser, BaseModel):
    party = models.ForeignKey(Party, on_delete=models.DO_NOTHING)
    company = models.ForeignKey(Company, on_delete=models.DO_NOTHING)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

    class Meta:
        db_table = 'user'


class Attribute(models.Model):
    TYPE_CHOICES = [
        ('mail', 'Correo electrónico'),
        ('phone', 'Teléfono'),
        ('link', 'Enlace'),
        ('other', 'Otro'),
    ]
    type = models.CharField(max_length=20, choices=TYPE_CHOICES)
    name = models.CharField(max_length=100)
    value = models.CharField(max_length=100)
    party = models.ForeignKey(Party, on_delete=models.DO_NOTHING)

    class Meta:
        db_table = 'attribute'


class Menu( BaseModel):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    url = models.CharField(max_length=100)
    parent = models.ForeignKey(
        'self', on_delete=models.DO_NOTHING, null=True, blank=True)

    class Meta:
        db_table = 'menu'


class Option(BaseModel):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    url = models.CharField(max_length=100)
    parent = models.ForeignKey(
        'self', on_delete=models.DO_NOTHING, null=True, blank=True)
    menu = models.ForeignKey(Menu, on_delete=models.DO_NOTHING)
    application = models.CharField(max_length=100, choices=[
        ('policy', 'Policy Center'),
        ('billing', 'Billing Center'),
        ('claims', 'Claims Center'),
        ('other', 'Otro'),
    ])

    class Meta:
        db_table = 'option'


class Action(BaseModel):
    class TipoAccion(models.TextChoices):
        LECTURA = 'read', 'Lectura'
        ESCRITURA = 'write', 'Escritura'
        MODIFICACION = 'update', 'Modificación'
        ELIMINACION = 'delete', 'Eliminación'

    user = models.ForeignKey(
        User, related_name='fk_action_user', on_delete=models.CASCADE)
    option = models.ForeignKey(
        Option, related_name='fk_action_role', on_delete=models.CASCADE)
    type = models.CharField(max_length=20, choices=TipoAccion.choices)

    class Meta:
        db_table = 'action'
        unique_together = ('option', 'type', 'user')
