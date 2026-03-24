from django.shortcuts import render, redirect
from .models import Student

def home(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        age = request.POST.get('age')

        Student.objects.create(
            name=name,
            email=email,
            age=age
        )
        return redirect('/')

    students = Student.objects.all()
    return render(request, 'home.html', {'students': students})