from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    ROLE_CHOICES = [
        ('admin', 'Admin'),
        ('lawyer', 'Lawyer'),
        ('paralegal', 'Paralegal'),
        ('intern', 'Intern'),
    ]
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='intern')
    phone = models.CharField(max_length=20, blank=True)
    department = models.CharField(max_length=100, blank=True)
    profile_picture = models.ImageField(upload_to='profiles/', blank=True, null=True)
    bio = models.TextField(blank=True)

    def __str__(self):
        return f"{self.get_full_name() or self.username} ({self.get_role_display()})"

    @property
    def is_admin_role(self):
        return self.role == 'admin'

    @property
    def is_lawyer(self):
        return self.role == 'lawyer'

    @property
    def is_paralegal(self):
        return self.role == 'paralegal'

    @property
    def is_intern(self):
        return self.role == 'intern'

    @property
    def can_edit_cases(self):
        return self.role in ['admin', 'lawyer']

    @property
    def can_manage_documents(self):
        return self.role in ['admin', 'lawyer', 'paralegal']
