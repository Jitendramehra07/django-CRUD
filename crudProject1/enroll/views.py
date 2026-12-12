from django.shortcuts import render,HttpResponseRedirect

from .forms import StudentRegistration

from .models import User
# Create your views here.

# def add_and_show(request):
#     return render(request,'enroll/add_and_show.html')



#This Function will ADD new Item and SHOW all Item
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

#This function will DELETE

def delete_data(request,id):
    #we can also do it from get but we will do it from post using form because it consider more secure
    if request.method == 'POST':
        pi = User.objects.get(pk=id)
        pi.delete()
        return HttpResponseRedirect('/')

