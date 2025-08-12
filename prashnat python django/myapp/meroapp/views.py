# from django.http import HttpResponse

# def home(request):
#     return HttpResponse("Hello I AM From Django")


from django.shortcuts import render

from .models import Employee
def home(request):

    employee = Employee.objects.all()
    return render(request, 'index.html',{"login":employee})