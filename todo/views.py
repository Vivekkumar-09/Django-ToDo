from django.shortcuts import render, redirect
from django.http import HttpResponse, Http404
from .models import Task

# Create your views here.
def addTask(request):
    try:
        if request.method == "POST":
            task = request.POST.get('task')
            print(task)
            Task.objects.create(task=task)
    except:
        raise Http404
    
    
    return redirect('home')
    