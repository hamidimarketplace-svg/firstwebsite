from django.shortcuts import render
from django.contrib.auth.forms import UserCreationForm
from .forms import *


def registerpage(request):
    form=Good()

    if request.method == 'POST':
        form=Good(request.POST)
        if form.is_valid():
            form.save()
    context = {'form':form}
    return render(request,'register.html',context)
def loginpage(request):
    context={}
    return render(request,'login.html',context)

# Create your views here.
