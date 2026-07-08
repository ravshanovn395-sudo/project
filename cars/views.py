from django.shortcuts import render,redirect
from .forms import CarForm
from .models import Car


def create_cars(request):
    form = CarForm(request.POST or None,request.FILES or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('/')

    return render(request,'car.html',{'form':form})


