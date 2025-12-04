from django.shortcuts import render, redirect, get_object_or_404
from .models import AddStudent
from .forms import AddStudentForm

def home(request):
    return render(request, 'home.html')

def add_students(request):
    if request.method == 'POST':
        form = AddStudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('view_student_list')
    else:
        form = AddStudentForm()
    return render(request, 'add_students.html', {'form': form})


def view_student_list(request):
    students = AddStudent.objects.all()
    return render(request, 'view_student_list.html', {'students': students})


def update(request, student_id):
    student = get_object_or_404(AddStudent, id=student_id)

    if request.method == 'POST':
        student.name = request.POST['name']
        student.email = request.POST['email']
        student.course = request.POST['course']
        student.join_date = request.POST['join_date']
        student.save()
        return redirect('view_student_list')

    return render(request, 'update.html', {'student': student})


def delete(request, student_id):
    student = get_object_or_404(AddStudent, id=student_id)
    student.delete()
    return redirect('view_student_list')
