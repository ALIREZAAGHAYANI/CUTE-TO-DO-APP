from django.db import models
from django.contrib.auth.models import (BaseUserManager, AbstractBaseUser, PermissionsMixin)
from django.utils.translation import gettext_lazy as _

# Create your models here.

class UserManager(BaseUserManager):
    """
    Custom User Model Manager where email is the unique identifiers
    for authentication instead of username.
    """

    def create_user(self, email, password, **extra_fields):
        """
        Create and return a regular user with the given email,
        password, and additional fields.
        """

        if not email:
            raise ValueError(_("The Email must be set"))
        if not password:
            raise ValueError(_("The Password must be set"))
        
        email= self.normalize_email(email).lower()
        user= self.model(email= email, **extra_fields)   
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password, **extra_fields):
        """
        Create and return a regular superuser with the given email,
        password, and additional fields.
        """

        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_active', True)
        extra_fields.setdefault('is_superuser', True)

        if extra_fields.get('is_staff') is not True:
            raise ValueError(_("The Superuser must have is_staff= True"))
        if extra_fields.get('is_active') is not True:
            raise ValueError(_("The Superuser must have is_active= True"))
        if extra_fields.get('is_superuser') is not True:
            raise ValueError(_("The Superuser must have is_superuser= True"))
        return self.create_user(email, password, **extra_fields)

class User(AbstractBaseUser, PermissionsMixin):
    """
    Define Custom User Model.
    """

    email= models.EmailField(max_length= 250, unique= True)
    is_staff= models.BooleanField(default= False)
    is_active= models.BooleanField(default= True)
    is_verified= models.BooleanField(default= False)

    objects= UserManager()

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = []

    date_joined= models.DateTimeField(auto_now_add= True)
    updated_date= models.DateTimeField(auto_now= True)

    def __str__(self):
        return self.email

class Profile(models.Model):
    """
    User Profile Model for storing additional personal information.
    """

    user= models.OneToOneField(User, on_delete= models.CASCADE, related_name= 'profile')
    first_name= models.CharField(max_length= 150, blank= True)
    last_name= models.CharField(max_length= 150, blank= True)
    image= models.ImageField(upload_to= 'profiles/', null= True, blank= True)
    description= models.TextField(blank= True)
    date_joined= models.DateTimeField(auto_now_add= True)
    updated_date= models.DateTimeField(auto_now= True)

    def __str__(self):
        return self.user.email