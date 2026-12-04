from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.shortcuts import redirect, render

from .forms import NoteForm
from .models import Note, Tag


@login_required
def note_list(request):
    notes = Note.objects.filter(owner=request.user).prefetch_related('tags')
    return render(request, 'notes/note_list.html', {'notes': notes})


@login_required
def note_create(request):
    if request.method == 'POST':
        form = NoteForm(request.POST)
        if form.is_valid():
            with transaction.atomic():
                note = form.save(commit=False)
                note.owner = request.user
                note.save()

                names = []
                for raw_name in form.cleaned_data['tags'].split(','):
                    name = raw_name.strip()
                    if name and name not in names:
                        names.append(name)

                for name in names:
                    tag, _ = Tag.objects.get_or_create(owner=request.user, name=name)
                    note.tags.add(tag)
            return redirect('note_list')
    else:
        form = NoteForm()

    return render(request, 'notes/note_form.html', {'form': form})
