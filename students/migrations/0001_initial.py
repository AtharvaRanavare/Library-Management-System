from django.db import migrations, models
import django.core.validators
import django.utils.timezone

class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [migrations.CreateModel(name='Student', fields=[
        ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
        ('student_id', models.CharField(max_length=30, unique=True)),
        ('full_name', models.CharField(max_length=100)),
        ('email', models.EmailField(max_length=254)),
        ('contact_number', models.CharField(max_length=15, validators=[django.core.validators.RegexValidator(r'^\+?[0-9]{10,15}$', 'Enter 10 to 15 digits, optionally starting with +.')])),
        ('department', models.CharField(max_length=100)),
        ('year_of_study', models.CharField(choices=[('1','Year 1'),('2','Year 2'),('3','Year 3'),('4','Year 4')], max_length=1)),
        ('registration_date', models.DateField(default=django.utils.timezone.localdate)),
    ], options={'ordering': ['student_id']})]
