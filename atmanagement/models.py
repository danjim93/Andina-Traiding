# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey and OneToOneField has `on_delete` set to the desired behavior
#   * Remove `managed = False` lines if you wish to allow Django to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.
from django.db import models
from .choices import paises



class Pais(models.Model):
    idpais = models.AutoField(primary_key=True)
    pais = models.CharField(max_length=100, blank=True, null=True)

    class Meta:
        db_table = 'pais'


class Situacioneconomica(models.Model):
    idsituacioneconomica = models.AutoField(primary_key=True)
    situacion = models.CharField(max_length=150)

    class Meta:
        db_table = 'situacioneconomica'


class Ciudad(models.Model):
    idciudad = models.AutoField(primary_key=True)
    ciudad = models.CharField(max_length=100, blank=True, null=True)
    idpais = models.ForeignKey('Pais', models.DO_NOTHING, db_column='idpais', blank=True, null=True, max_length=3, default='1')
    idsituacioneconomica = models.ForeignKey(Situacioneconomica, models.DO_NOTHING, db_column='idsituacioneconomica', blank=True, null=True, max_length=3, default='1')

    class Meta:
        db_table = 'ciudad'


class Comisionista(models.Model):
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    tipoid = models.CharField(max_length=100)
    numeroid = models.CharField(max_length=100)
    correo = models.CharField(max_length=100)
    telefono = models.CharField(max_length=100)
    idciudad = models.ForeignKey('Ciudad', models.DO_NOTHING, db_column='idciudad')
    idpais = models.ForeignKey('Pais', models.DO_NOTHING, db_column='idpais')
    idcomisionista = models.AutoField(primary_key=True)
    direccion = models.CharField(max_length=100)
    idusuario = models.IntegerField()

    class Meta:
        db_table = 'comisionista'

class Empresa(models.Model):
    empresa = models.CharField(max_length=100)
    tipoid = models.CharField(max_length=100)
    numeroid = models.CharField(max_length=100)
    idpais = models.ForeignKey('Pais', models.DO_NOTHING, db_column='idpais')
    idciudad = models.ForeignKey('Ciudad', models.DO_NOTHING, db_column='idciudad')
    nombrerepresentante = models.CharField(max_length=100)
    telefonorepresentante = models.CharField(max_length=100)
    correorepresentante = models.CharField(max_length=100)
    cantidadempleados = models.IntegerField()
    idempresa = models.AutoField(primary_key=True)

    class Meta:
        db_table = 'empresa'


class Inversionista(models.Model):
    username = models.CharField(max_length=50, blank=True, null=True)
    nombre = models.CharField(max_length=50, blank=True, null=True)
    apellido = models.CharField(max_length=50, blank=True, null=True)
    tipoid = models.CharField(max_length=45, blank=True, null=True)
    numeroid = models.CharField(max_length=45, blank=True, null=True)
    correo = models.CharField(max_length=100, blank=True, null=True)
    telefono = models.IntegerField(blank=True, null=True)
    idciudad = models.ForeignKey(Ciudad, models.DO_NOTHING, db_column='idciudad', blank=True, null=True)
    idpais = models.ForeignKey('Pais', models.DO_NOTHING, db_column='idpais', blank=True, null=True)
    idinversionista = models.AutoField(primary_key=True)
    direccion = models.CharField(max_length=100, blank=True, null=True)

    class Meta:
        db_table = 'inversionista'

class Bolsa(models.Model):
    idbolsa = models.AutoField(primary_key=True)
    bolsa = models.CharField(max_length=45)
    idciudad = models.ForeignKey('Ciudad', models.DO_NOTHING, db_column='idciudad')

    class Meta:
        db_table = 'bolsa'
        
        
class Orden(models.Model):
    idorden = models.AutoField(primary_key=True)
    idinversionista = models.ForeignKey(Inversionista, models.DO_NOTHING, db_column='idinversionista', blank=True, null=True)
    operacion = models.CharField(max_length=45, blank=True, null=True)
    accion = models.CharField(max_length=45, blank=True, null=True)
    precio = models.FloatField(blank=True, null=True)
    cantidad = models.IntegerField(blank=True, null=True)
    g_y_p = models.FloatField(db_column='G y P', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    fecha = models.DateTimeField(blank=True, null=True)
    activa = models.CharField(db_column='Activa', max_length=1, blank=True, null=True)  # Field name made lowercase.

    class Meta:
        db_table = 'orden'
        
class Accion(models.Model):
    idaccion = models.AutoField(primary_key=True)
    accion = models.CharField(max_length=45)
    idbolsa = models.ForeignKey('Bolsa', models.DO_NOTHING, db_column='idbolsa')
    quote = models.CharField(max_length=45)
    precio = models.FloatField(blank=True)

    class Meta:
        db_table = 'accion'