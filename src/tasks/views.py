from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_http_methods, require_POST

from .forms import TaskForm
from .models import Task


@login_required
def task_list(request):
    tasks = Task.objects.filter(owner=request.user)
    return render(request, 'tasks/task_list.html', {
        'pending_tasks': tasks.filter(is_completed=False),
        'completed_tasks': tasks.filter(is_completed=True),
    })


@login_required
def task_create(request):
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.owner = request.user
            task.save()
            return redirect('task_list')
    else:
        form = TaskForm()

    return render(request, 'tasks/task_form.html', {
        'form': form,
        'page_title': 'Add task',
        'heading': 'Add a task',
        'submit_label': 'Save task',
    })


@login_required
@require_http_methods(['GET', 'POST'])
def task_edit(request, task_id):
    task = get_object_or_404(Task, pk=task_id, owner=request.user)
    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            return redirect('task_list')
    else:
        form = TaskForm(instance=task)

    return render(request, 'tasks/task_form.html', {
        'form': form,
        'page_title': 'Edit task',
        'heading': 'Edit task',
        'submit_label': 'Save changes',
    })


@login_required
@require_http_methods(['GET', 'POST'])
def task_delete(request, task_id):
    task = get_object_or_404(Task, pk=task_id, owner=request.user)
    if request.method == 'POST':
        task.delete()
        return redirect('task_list')

    return render(request, 'tasks/task_confirm_delete.html', {'task': task})


@login_required
@require_POST
def task_complete(request, task_id):
    task = get_object_or_404(Task, pk=task_id, owner=request.user)
    task.is_completed = True
    task.save(update_fields=['is_completed'])
    return redirect('task_list')
