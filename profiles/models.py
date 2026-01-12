from django.db import models
from django.contrib.auth.models import User
# Create your models here.
DEPARTMENT_CHOICES = [
    ('CSE', 'Computer Science'),
    ('IT', 'Information Technology'),
    ('ECE', 'Electronics'),
    ('ME', 'Mechanical'),
    ('CE', 'Civil'),
]

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    roll_number = models.CharField(max_length=20, unique=True)
    department = models.CharField(
        max_length=10,
        choices=DEPARTMENT_CHOICES
    )
    image = models.ImageField(
        upload_to='profile_images/',
        default='profile_images/default.png',
        blank=True
    )

    def __str__(self):
        return self.user.username
