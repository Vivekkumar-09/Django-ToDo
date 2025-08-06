from django.http import HttpResponse
from django.shortcuts import render
from todo.models import Task

def Home(request):
    completed_task = Task.objects.filter(is_completed=True)
    incompleted_task = Task.objects.filter(is_completed=False).order_by("updated_at")

    context = {
        "completed_task" : completed_task,
        "incompleted_task" : incompleted_task
    }
    return render(request, "home.html", context)