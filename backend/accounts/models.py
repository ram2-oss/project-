from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    Role_Choice= (
        ('admin', 'Admin'),
        ('staff', 'Staff'),
        ('manager', 'Manager'),
    )

    role = models.CharField(max_length=20, choices=Role_Choice, default='staff')
    email = models.EmailField(unique=True)
    phone_number = models.CharField(max_length=15, blank=True, null=True)
    address = models.CharField(max_length=255, blank=True, null=True)

    @property
    def is_admin(self):
        return self.role == 'admin' 
    @property
    def is_staff(self):
        return self.role == 'staff'
    @property
    def is_manager(self):
        return self.role == 'manager'   
    def save(self, *args, **kwargs):
        if self.role == 'admin':
            self.is_superuser = True
            self.is_staff = True
        elif self.role == 'staff':
            self.is_superuser = False
            self.is_staff = True
        elif self.role == 'manager':
            self.is_superuser = False
            self.is_staff = True
        super().save(*args, **kwargs)
    
