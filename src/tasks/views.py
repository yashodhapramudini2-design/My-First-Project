from django.contrib.auth.decorators import login_required
from django.db.models import F
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_http_methods, require_POST

from .forms import TaskFilterForm, TaskForm
from .models import Task


@login_required
def task_list(request):
    tasks = Task.objects.filter(owner=request.user)
    filter_form = TaskFilterForm(request.GET or None, owner=request.user)
    pending_tasks = []
    completed_tasks = []
    show_pending = True
    show_completed = True

    if not filter_form.is_bound:
        q = ''
        course = ''
        status = ''
    elif filter_form.is_valid():
        q = filter_form.cleaned_data['q'].strip()
        course = filter_form.cleaned_data['course']
        status = filter_form.cleaned_data['status']
    else:
        q = course = status = ''
        show_pending = False
        show_completed = False

    if not filter_form.errors:
        if q:
            tasks = tasks.filter(title__icontains=q)
        if course:
            tasks = tasks.filter(course=course)
        show_pending = status in ('', 'All', 'Pending')
        show_completed = status in ('', 'All', 'Completed')
        if show_pending:
            pending_tasks = tasks.filter(is_completed=False).order_by(
                F('due_date').asc(nulls_last=True)
            )
        if show_completed:
            completed_tasks = tasks.filter(is_completed=True)

    return render(request, 'tasks/task_list.html', {
        'filter_form': filter_form,
        'pending_tasks': pending_tasks,
        'completed_tasks': completed_tasks,
        'show_pending': show_pending,
        'show_completed': show_completed,
        'filters_active': any(request.GET.get(name) not in (None, '') for name in ('q', 'course', 'status')),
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
