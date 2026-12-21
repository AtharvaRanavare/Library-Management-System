from django.test import TestCase
from django.urls import reverse
from .models import Student

class StudentTests(TestCase):
    def setUp(self):
        self.data = {'student_id':'ST001', 'full_name':'Asha Patil', 'email':'asha@example.com', 'contact_number':'9876543210', 'department':'Computer', 'year_of_study':'2', 'registration_date':'2026-01-01'}
    def test_crud_and_search(self):
        self.assertEqual(self.client.post(reverse('students:create'), self.data).status_code, 302)
        student = Student.objects.get(student_id='ST001')
        self.assertContains(self.client.get(reverse('students:list'), {'q':'asha'}), 'Asha Patil')
        self.assertContains(self.client.get(reverse('students:list'), {'q':'ST001'}), 'Asha Patil')
        self.assertEqual(self.client.post(reverse('students:edit', args=[student.pk]), {**self.data, 'full_name':'Asha J Patil'}).status_code, 302)
        student.refresh_from_db()
        self.assertEqual(student.full_name, 'Asha J Patil')
        self.client.get(reverse('students:delete', args=[student.pk]))
        self.assertTrue(Student.objects.filter(pk=student.pk).exists())
        self.client.post(reverse('students:delete', args=[student.pk]))
        self.assertFalse(Student.objects.filter(pk=student.pk).exists())
    def test_invalid_and_duplicate(self):
        self.client.post(reverse('students:create'), self.data)
        response = self.client.post(reverse('students:create'), self.data)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Student.objects.count(), 1)
        response = self.client.post(reverse('students:create'), {**self.data, 'student_id':'ST002', 'email':'bad', 'contact_number':'123'})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Student.objects.count(), 1)
