from django.shortcuts import render, get_object_or_404
from .models import Student, Project

def home(request):
    students = Student.objects.all().order_by('name')
    latest_projects = Project.objects.select_related('student').all()[:6]
    return render(request, 'portafolio/index.html', {'students': students, 'latest_projects': latest_projects})

def student_detail(request, slug):
    student = get_object_or_404(Student, slug=slug)
    return render(request, 'portafolio/student_detail.html', {'student': student})

def project_detail(request, slug):
    project = get_object_or_404(Project, slug=slug)
    return render(request, 'portafolio/project_detail.html', {'project': project})
