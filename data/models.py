# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey and OneToOneField has `on_delete` set to the desired behavior
#   * Remove `managed = False` lines if you wish to allow Django to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.
from django.db import models
from django.core.validators import FileExtensionValidator
from django_resized import ResizedImageField


class AuthGroup(models.Model):
    name = models.CharField(unique=True, max_length=150)

    class Meta:
        managed = False
        db_table = 'auth_group'


class AuthGroupPermissions(models.Model):
    id = models.BigAutoField(primary_key=True)
    group = models.ForeignKey(AuthGroup, models.DO_NOTHING)
    permission = models.ForeignKey('AuthPermission', models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'auth_group_permissions'
        unique_together = (('group', 'permission'),)


class AuthPermission(models.Model):
    name = models.CharField(max_length=255)
    content_type = models.ForeignKey('DjangoContentType', models.DO_NOTHING)
    codename = models.CharField(max_length=100)

    class Meta:
        managed = False
        db_table = 'auth_permission'
        unique_together = (('content_type', 'codename'),)


class AuthUser(models.Model):
    password = models.CharField(max_length=128)
    last_login = models.DateTimeField(blank=True, null=True)
    is_superuser = models.IntegerField()
    username = models.CharField(unique=True, max_length=150)
    first_name = models.CharField(max_length=150)
    last_name = models.CharField(max_length=150)
    email = models.CharField(max_length=254)
    is_staff = models.IntegerField()
    is_active = models.IntegerField()
    date_joined = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'auth_user'


class AuthUserGroups(models.Model):
    id = models.BigAutoField(primary_key=True)
    user = models.ForeignKey(AuthUser, models.DO_NOTHING)
    group = models.ForeignKey(AuthGroup, models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'auth_user_groups'
        unique_together = (('user', 'group'),)


class AuthUserUserPermissions(models.Model):
    id = models.BigAutoField(primary_key=True)
    user = models.ForeignKey(AuthUser, models.DO_NOTHING)
    permission = models.ForeignKey(AuthPermission, models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'auth_user_user_permissions'
        unique_together = (('user', 'permission'),)


class Customer(models.Model):
    user_id = models.BigAutoField(primary_key=True)
    firstname = models.CharField(max_length=100)
    lastname = models.CharField(max_length=100)
    email = models.CharField(unique=True, max_length=50)
    mobileno = models.CharField(unique=True, max_length=15)
    alternate_mobileno = models.CharField(unique=True, max_length=15, blank=True, null=True)
    address = models.CharField(db_column='Address', max_length=300)  # Field name made lowercase.
    zipcode = models.IntegerField()
    image = ResizedImageField(upload_to='customer_images/', force_format = "PNG", max_length=225, blank=True, null=True)
    user_password = models.CharField(max_length=500)
    create_at = models.DateTimeField(auto_now_add=True ,blank=True, null=True)
    update_at = models.DateTimeField(auto_now=True ,blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'customer'


class DjangoAdminLog(models.Model):
    action_time = models.DateTimeField()
    object_id = models.TextField(blank=True, null=True)
    object_repr = models.CharField(max_length=200)
    action_flag = models.PositiveSmallIntegerField()
    change_message = models.TextField()
    content_type = models.ForeignKey('DjangoContentType', models.DO_NOTHING, blank=True, null=True)
    user = models.ForeignKey(AuthUser, models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'django_admin_log'


class DjangoContentType(models.Model):
    app_label = models.CharField(max_length=100)
    model = models.CharField(max_length=100)

    class Meta:
        managed = False
        db_table = 'django_content_type'
        unique_together = (('app_label', 'model'),)


class DjangoMigrations(models.Model):
    id = models.BigAutoField(primary_key=True)
    app = models.CharField(max_length=255)
    name = models.CharField(max_length=255)
    applied = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'django_migrations'


class DjangoSession(models.Model):
    session_key = models.CharField(primary_key=True, max_length=40)
    session_data = models.TextField()
    expire_date = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'django_session'

class Feedback(models.Model):
    feedback_id = models.BigAutoField(primary_key=True)
    feedback_message = models.CharField(max_length=300, blank=True, null=True)
    feedback_image = ResizedImageField(upload_to='feedback_images/', max_length=225, blank=True, null=True, force_format = "PNG")
    feedback_video = models.FileField(upload_to='feedback_videos/', validators=[FileExtensionValidator(allowed_extensions=['mp4'])] ,max_length=500, blank=True, null=True)
    feedback_date = models.DateTimeField(auto_now_add=True ,blank=True, null=True)
    order = models.ForeignKey('Orders', models.DO_NOTHING, blank=True, null=True)
    product = models.ForeignKey('Products', models.DO_NOTHING, blank=True, null=True)
    
    class Meta:
        managed = False
        db_table = 'feedback'

class Orders(models.Model):
    order_id = models.BigAutoField(primary_key=True)
    quantity = models.IntegerField()
    order_amount = models.BigIntegerField()
    order_status = models.CharField(max_length=20, blank=True, null=True)
    payment_type = models.CharField(max_length=30)
    payment_status = models.CharField(max_length=20, blank=True, null=True)
    razorpay_order_id = models.CharField(max_length=150, blank=True, null=True)
    razorpay_payment_id = models.CharField(unique=True, max_length=200, blank=True, null=True)
    razorpay_signature = models.CharField(max_length=250, blank=True, null=True)
    shipping_address = models.CharField(max_length=400)
    cancel_reason = models.TextField(blank=True, null=True)
    create_at = models.DateTimeField(auto_now_add=True ,blank=True, null=True)
    updated_at = models.DateTimeField(auto_now=True ,blank=True, null=True)
    user = models.ForeignKey(Customer, models.DO_NOTHING)
    vendor = models.ForeignKey('Vendor', models.DO_NOTHING)
    product = models.ForeignKey('Products', models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'orders'


class Products(models.Model):
    product_id = models.BigAutoField(primary_key=True)
    product_name = models.CharField(max_length=50)
    product_specs = models.CharField(max_length=400, blank=True, null=True)
    product_type = models.CharField(max_length=50)
    product_price = models.BigIntegerField()
    product_stock = models.BigIntegerField()
    product_status = models.CharField(max_length=20)
    product_description = models.TextField()
    product_image = ResizedImageField(upload_to='product_images/', force_format = "PNG", max_length=225, blank=True, null=True)
    product_video = models.FileField(upload_to='product_videos/', validators=[FileExtensionValidator(allowed_extensions='mp4')] ,max_length=500, blank=True, null=True)
    create_at = models.DateTimeField(auto_now_add=True ,blank=True, null=True)
    vendor = models.ForeignKey('Vendor', models.DO_NOTHING, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'products'

class Search(models.Model):
    search_id = models.BigAutoField(primary_key=True)
    search_data = models.CharField(max_length=200, blank=True, null=True)
    search_date = models.DateTimeField(auto_now_add=True ,blank=True, null=True)
    user = models.ForeignKey(Customer, models.DO_NOTHING, blank=True, null=True)
    product = models.ForeignKey(Products, models.DO_NOTHING, blank=True, null=True)
    vendor_id = models.BigIntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'search'
        
class Vendor(models.Model):
    vendor_id = models.BigAutoField(primary_key=True)
    firstname = models.CharField(max_length=100)
    lastname = models.CharField(max_length=100)
    email = models.CharField(unique=True, max_length=50)
    mobileno = models.CharField(unique=True, max_length=15)
    image = ResizedImageField(upload_to='customer_images/', force_format = "PNG", max_length=225, blank=True, null=True)
    vendor_type = models.CharField(max_length=50, blank=True, null=True)
    vendor_password = models.CharField(max_length=500)
    create_at = models.DateTimeField(auto_now_add=True ,blank=True, null=True)
    update_at = models.DateTimeField(auto_now=True ,blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'vendor'
