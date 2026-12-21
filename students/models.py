from django.db import models
from django.core.validators import RegexValidator
from django.utils import timezone

class Student(models.Model):
    YEAR_CHOICES = [(str(i), f'Year {i}') for i in range(1, 5)]
    student_id = models.CharField(max_length=30, unique=True)
    full_name = models.CharField(max_length=100)
    email = models.EmailField()
    contact_number = models.CharField(max_length=15, validators=[RegexValidator(r'^\+?[0-9]{10,15}$', 'Enter 10 to 15 digits, optionally starting with +.')])
    department = models.CharField(max_length=100)
    year_of_study = models.CharField(max_length=1, choices=YEAR_CHOICES)
    registration_date = models.DateField(default=timezone.localdate)
    class Meta:
        ordering = ['student_id']
    def __str__(self):
        return f'{self.student_id} - {self.full_name}'
