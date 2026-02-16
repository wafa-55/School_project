from django.shortcuts import render
from .models import students
# Create your views here.


def show_students(request):
    # جلب جميع الطلاب من قاعدة البيانات
    data = students.objects.all() 
    return render(request, 'student_list.html', {'all_students': data})