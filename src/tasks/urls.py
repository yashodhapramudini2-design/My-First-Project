from django.urls import path

from .views import task_complete, task_create, task_list

urlpatterns = [
    path('', task_list, name='task_list'),
    path('new/', task_create, name='task_create'),
    path('<int:task_id>/complete/', task_complete, name='task_complete'),
]
