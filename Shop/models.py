from django.db import models

class Role(models.Model):
    role_id = models.AutoField(primary_key=True)
    role_name = models.CharField(max_length=100, unique=True)

    class Meta:
        managed = False
        db_table = 'roles'

class User(models.Model):
    login = models.CharField(max_length=50, primary_key=True)
    last_name = models.CharField(max_length=100)
    first_name = models.CharField(max_length=100)
    middle_name = models.CharField(max_length=100, blank=True, null=True)
    role = models.ForeignKey(Role, models.RESTRICT, db_column='role_id')

    class Meta:
        managed = False
        db_table = 'users'

class Category(models.Model):
    category_id = models.AutoField(primary_key=True)
    category_name = models.CharField(max_length=100, unique=True)

    class Meta:
        managed = False
        db_table = 'categories'

class Subcategory(models.Model):
    subcategory_id = models.AutoField(primary_key=True)
    subcategory_name = models.CharField(max_length=100, unique=True)
    category = models.ForeignKey(Category, models.RESTRICT, db_column='category_id')

    class Meta:
        managed = False
        db_table = 'subcategories'

class Manufacturer(models.Model):
    manufacturer_id = models.AutoField(primary_key=True)
    manufacturer_name = models.CharField(max_length=100, unique=True)

    class Meta:
        managed = False
        db_table = 'manufacturers'

class Product(models.Model):
    article = models.CharField(max_length=50, primary_key=True)
    product_name = models.CharField(max_length=255)
    subcategory = models.ForeignKey(Subcategory, models.RESTRICT, db_column='subcategory_id')
    manufacturer = models.ForeignKey(Manufacturer, models.RESTRICT, db_column='manufacturer_id')
    description = models.TextField(blank=True, null=True)
    material = models.CharField(max_length=255, blank=True, null=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.CharField(max_length=255, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'products'

class Variant(models.Model):
    variant_id = models.AutoField(primary_key=True)
    variant_value = models.CharField(max_length=100, unique=True)

    class Meta:
        managed = False
        db_table = 'variants'

class StockItem(models.Model):
    # Теперь используется стандартный id от Django
    product = models.ForeignKey(Product, models.CASCADE, db_column='article')
    variant = models.ForeignKey(Variant, models.RESTRICT, db_column='variant_id')
    quantity = models.IntegerField(default=0)

    class Meta:
        managed = False
        db_table = 'stock_items'

class Order(models.Model):
    order_number = models.IntegerField(primary_key=True)
    order_date = models.DateTimeField()
    user = models.ForeignKey(User, models.RESTRICT, db_column='login')

    class Meta:
        managed = False
        db_table = 'orders'

class OrderItem(models.Model):
    # Теперь используется стандартный id от Django
    order = models.ForeignKey(Order, models.CASCADE, db_column='order_number')
    product = models.ForeignKey(Product, models.RESTRICT, db_column='article')
    variant = models.ForeignKey(Variant, models.RESTRICT, db_column='variant_id')
    quantity = models.IntegerField()
    unit_price = models.DecimalField(max_digits=10, decimal_places=2)

    class Meta:
        managed = False
        db_table = 'order_items'