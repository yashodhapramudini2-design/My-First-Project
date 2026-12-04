from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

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

    return render(request, 'tasks/task_form.html', {'form': form})


@login_required
@require_POST
def task_complete(request, task_id):
    task = get_object_or_404(Task, pk=task_id, owner=request.user)
    task.is_completed = True
    task.save(update_fields=['is_completed'])
    return redirect('task_list')
