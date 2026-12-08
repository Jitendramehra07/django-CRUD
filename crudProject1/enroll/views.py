from django.shortcuts import render

from .forms import StudentRegistration
# Create your views here.

# def add_and_show(request):
#     return render(request,'enroll/add_and_show.html')


def add_show(request):
    if request.method == 'POST':
        fm = StudentRegistration(request.POST)
    else:
        fm = StudentRegistration()
    return render(request,'enroll/add_and_show.html',{'form':fm})