from django.urls import path
from . import views
app_name = 'students'
urlpatterns = [
    path('students/', views.student_list, name='list'),
    path('students/add/', views.student_create, name='create'),
    path('students/<int:pk>/edit/', views.student_edit, name='edit'),
    path('students/<int:pk>/delete/', views.student_delete, name='delete'),
    path('', views.student_list, name='home'),
]
