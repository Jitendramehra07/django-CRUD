from django.shortcuts import render

from .forms import StudentRegistration

from .models import User
# Create your views here.

# def add_and_show(request):
#     return render(request,'enroll/add_and_show.html')


def add_show(request):
    if request.method == 'POST':
        fm = StudentRegistration(request.POST)
        # if fm.is_valid():
        #     fm.save()
        if fm.is_valid():
            nm = fm.cleaned_data['name']
            eml = fm.cleaned_data['email']
            pw = fm.cleaned_data['password']
            reg = User(name=nm,email=eml,password=pw)
            reg.save()
            fm = StudentRegistration()
    else:
        fm = StudentRegistration()
    stu = User.objects.all()
    return render(request,'enroll/add_and_show.html',{'form':fm,'student':stu})