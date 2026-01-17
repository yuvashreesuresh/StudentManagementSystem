from django.shortcuts import render,redirect
from .models import *
from django.db.models import Q
from django.contrib.auth.decorators import login_required

# Create your views here.
@login_required
def home(request):
    if request.method == 'POST':
        #Fetch the data
        print(request.POST)#Querydict
        a = request.POST['name']
        b = request.POST['course']
        c = request.POST['percentage']
        Student.objects.create(
            name = a,
            course = b,
            percentage = c
        )
        return redirect('display')
    return render(request,'home.html')

#display the details
@login_required
def display(request):
    a = Student.objects.filter(host=request.user)
    if request.method == 'POST':
        s = request.POST['s']
        b = Student.objects.filter(
            (Q(name__icontains=s)|Q(course__icontains=s)|Q(percentage__icontains=s)&Q(host=request.user))
        )
    else:
        b = Student.objects.filter(host=request.user)
    return render(request,'display.html',{'a':b})

#update
def update(request,pk):
    data = Student.objects.get(id=pk)
    if request.method == 'POST':
        a = request.POST['name']
        b = request.POST['course']
        c = request.POST['percentage']
        data.name = a
        data.course = b
        data.percentage = c
        data.save()
        return redirect('display')
    return render(request,'update.html')

def delete(request,pk):   
    data = Student.objects.get(id=pk)
    data.delete()
    return redirect('display')

@login_required
def about(request):
    return render(request,'about.html')