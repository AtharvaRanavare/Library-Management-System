from django.contrib import messages
from django.db.models import Q
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_http_methods
from .models import Student
from .forms import StudentForm

@require_http_methods(['GET'])
def student_list(request):
    query = request.GET.get('q', '').strip()
    students = Student.objects.all()
    if query:
        students = students.filter(Q(full_name__icontains=query) | Q(student_id__icontains=query))
    return render(request, 'students/student_list.html', {'students': students, 'query': query})

@require_http_methods(['GET', 'POST'])
def student_create(request):
    form = StudentForm(request.POST if request.method == 'POST' else None)
    if request.method == 'POST':
        if form.is_valid():
            form.save()
            messages.success(request, 'Student registered successfully.')
            return redirect('students:list')
        messages.error(request, 'Please correct the errors below.')
    return render(request, 'students/student_form.html', {'form': form, 'heading': 'Register Student'})

@require_http_methods(['GET', 'POST'])
def student_edit(request, pk):
    student = get_object_or_404(Student, pk=pk)
    form = StudentForm(request.POST if request.method == 'POST' else None, instance=student)
    if request.method == 'POST':
        if form.is_valid():
            form.save()
            messages.success(request, 'Student updated successfully.')
            return redirect('students:list')
        messages.error(request, 'Please correct the errors below.')
    return render(request, 'students/student_form.html', {'form': form, 'heading': 'Edit Student'})

@require_http_methods(['GET', 'POST'])
def student_delete(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        student.delete()
        messages.success(request, 'Student deleted successfully.')
        return redirect('students:list')
    return render(request, 'students/student_confirm_delete.html', {'student': student})
