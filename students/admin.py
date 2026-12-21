from django.contrib import admin
from .models import Student

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('student_id', 'full_name', 'email', 'department', 'year_of_study', 'registration_date')
    search_fields = ('student_id', 'full_name')
    list_filter = ('department', 'year_of_study')
