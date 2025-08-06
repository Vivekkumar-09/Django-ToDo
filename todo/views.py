from django.shortcuts import render, redirect, get_object_or_404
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
    

def mark_as_done(request, pk):
    task = get_object_or_404(Task, pk=pk)
    task.is_completed = True
    task.save()

    return redirect('home')


def mark_as_undone(request, pk):
    task = get_object_or_404(Task, pk=pk)
    task.is_completed = False
    task.save()
    
    return redirect('home')

def edit_task(request, pk):
    prev_task = get_object_or_404(Task, pk=pk)

    if request.method == "POST":
        new_task = request.POST['task']
        prev_task.task = new_task
        prev_task.save()
        return redirect('home')
    
    else:
        context = {
            'prev_task':prev_task
        }
        return render(request, "edit_task.html", context)

def delete_task(request, pk):
    task = get_object_or_404(Task, pk=pk)
    task.delete()
    
    return redirect('home')
