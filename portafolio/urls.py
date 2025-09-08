from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('estudiante/<slug:slug>/', views.student_detail, name='student_detail'),
    path('proyecto/<slug:slug>/', views.project_detail, name='project_detail'),
]

