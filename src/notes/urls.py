from django.urls import path

from .views import note_create, note_list

urlpatterns = [
    path('', note_list, name='note_list'),
    path('new/', note_create, name='note_create'),
]
