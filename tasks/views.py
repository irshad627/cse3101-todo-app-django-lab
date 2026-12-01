from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render

from .forms import TodoForm
from .models import Todo


def task_list(request):
    tasks = Todo.objects.all() 
    return render(request, "tasks/task_list.html", {"tasks": tasks})


def task_detail(request, pk):
    task = get_object_or_404(Todo, pk=pk)
    return render(request, "tasks/task_detail.html", {"task": task})


def task_create(request):
    if request.method == "POST":
        form = TodoForm(request.POST)
        if form.is_valid():
            task = form.save()
            messages.success(request, f'Task "{task.title}" was added.')
            return redirect("tasks:list")
    else:
        form = TodoForm()
    return render(request, "tasks/task_form.html", {"form": form, "mode": "create"})


def task_update(request, pk):
    task = get_object_or_404(Todo, pk=pk)
    if request.method == "POST":
        form = TodoForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            messages.success(request, f'Task "{task.title}" was updated.')
            return redirect("tasks:detail", pk=task.pk)
    else:
        form = TodoForm(instance=task)
    return render(
        request, "tasks/task_form.html", {"form": form, "task": task, "mode": "edit"}
    )


def task_delete(request, pk):
    task = get_object_or_404(Todo, pk=pk)
    if request.method == "POST":  
        title = task.title
        task.delete()
        messages.success(request, f'Task "{title}" was deleted.')
        return redirect("tasks:list")
    return render(request, "tasks/task_confirm_delete.html", {"task": task})
