# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey and OneToOneField has `on_delete` set to the desired behavior
#   * Remove `managed = False` lines if you wish to allow Django to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.
from django.db import models


class Categories(models.Model):
    categoryid = models.AutoField(db_column='CategoryID', primary_key=True)  # Field name made lowercase.
    category = models.TextField(db_column='Category', unique=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Categories'


class Manufacturers(models.Model):
    manufacturerid = models.AutoField(db_column='ManufacturerID', primary_key=True)  # Field name made lowercase.
    manufacturer = models.TextField(db_column='Manufacturer', unique=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Manufacturers'


class Orderitems(models.Model):
    orderitemid = models.AutoField(db_column='OrderItemID', primary_key=True)  # Field name made lowercase.
    ordersid = models.ForeignKey('Orders', models.DB_CASCADE, db_column='OrdersID')  # Field name made lowercase.
    productvariantid = models.ForeignKey('ProductVariants', models.DO_NOTHING, db_column='ProductVariantID')  # Field name made lowercase.
    quantity = models.IntegerField(db_column='Quantity')  # Field name made lowercase.
    unitprice = models.FloatField(db_column='UnitPrice')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'OrderItems'


class Orders(models.Model):
    ordersid = models.AutoField(db_column='OrdersID', primary_key=True)  # Field name made lowercase.
    number = models.IntegerField(db_column='Number', unique=True)  # Field name made lowercase.
    orderdate = models.TextField(db_column='OrderDate')  # Field name made lowercase.
    userid = models.ForeignKey('Users', models.DO_NOTHING, db_column='UserID')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Orders'


class ProductVariants(models.Model):
    productvariantid = models.AutoField(db_column='ProductVariantID', primary_key=True)  # Field name made lowercase.
    productid = models.ForeignKey('Products', models.DO_NOTHING, db_column='ProductID')  # Field name made lowercase.
    variantid = models.ForeignKey('Variants', models.DO_NOTHING, db_column='VariantID')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Product_Variants'


class Products(models.Model):
    productid = models.TextField(db_column='ProductID', primary_key=True)  # Field name made lowercase.
    subcategoryid = models.ForeignKey('Subcategories', models.DO_NOTHING, db_column='SubcategoryID')  # Field name made lowercase.
    manufacturerid = models.ForeignKey(Manufacturers, models.DO_NOTHING, db_column='ManufacturerID')  # Field name made lowercase.
    productname = models.TextField(db_column='ProductName')  # Field name made lowercase.
    image = models.TextField(db_column='Image', blank=True, null=True)  # Field name made lowercase.
    description = models.TextField(db_column='Description', blank=True, null=True)  # Field name made lowercase.
    material = models.TextField(db_column='Material', blank=True, null=True)  # Field name made lowercase.
    currentprice = models.FloatField(db_column='CurrentPrice')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Products'


class Roles(models.Model):
    roleid = models.AutoField(db_column='RoleID', primary_key=True)  # Field name made lowercase.
    role = models.TextField(db_column='Role', unique=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Roles'


class StockItems(models.Model):
    productvariantid = models.OneToOneField(ProductVariants, models.DB_CASCADE, db_column='ProductVariantID', primary_key=True)  # Field name made lowercase.
    availablequantity = models.IntegerField(db_column='AvailableQuantity')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Stock_Items'


class Subcategories(models.Model):
    subcategoryid = models.AutoField(db_column='SubcategoryID', primary_key=True)  # Field name made lowercase.
    categoryid = models.ForeignKey(Categories, models.DO_NOTHING, db_column='CategoryID')  # Field name made lowercase.
    subcategory = models.TextField(db_column='Subcategory')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Subcategories'


class Users(models.Model):
    userid = models.AutoField(db_column='UserID', primary_key=True)  # Field name made lowercase.
    lastname = models.TextField(db_column='LastName')  # Field name made lowercase.
    firstname = models.TextField(db_column='FirstName')  # Field name made lowercase.
    middlename = models.TextField(db_column='MiddleName', blank=True, null=True)  # Field name made lowercase.
    login = models.TextField(db_column='Login', unique=True)  # Field name made lowercase.
    roleid = models.ForeignKey(Roles, models.DO_NOTHING, db_column='RoleID')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Users'


class Variants(models.Model):
    variantid = models.AutoField(db_column='VariantID', primary_key=True)  # Field name made lowercase.
    variant = models.TextField(db_column='Variant', unique=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Variants'
