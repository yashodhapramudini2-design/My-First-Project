from django import forms

from .models import Task


class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ('title', 'course', 'due_date', 'due_time', 'description', 'priority')
        widgets = {
            'due_date': forms.DateInput(attrs={'type': 'date'}),
            'due_time': forms.TimeInput(attrs={'type': 'time'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['priority'].required = False
        if not self.instance.pk:
            self.initial.setdefault('priority', Task.Priority.MEDIUM)

    def clean_priority(self):
        priority = self.cleaned_data.get('priority')
        if priority:
            return priority
        if self.instance.pk:
            return self.instance.priority
        return Task.Priority.MEDIUM


class TaskFilterForm(forms.Form):
    q = forms.CharField(required=False, label='Search')
    course = forms.ChoiceField(required=False, label='Course')
    status = forms.ChoiceField(
        required=False,
        label='Status',
        choices=(
            ('All', 'All'),
            ('Pending', 'Pending'),
            ('Completed', 'Completed'),
        ),
    )

    def __init__(self, *args, owner=None, **kwargs):
        super().__init__(*args, **kwargs)
        course_choices = [('', 'All courses')]
        if owner is not None:
            courses = (
                Task.objects.filter(owner=owner)
                .exclude(course='')
                .values_list('course', flat=True)
                .distinct()
                .order_by('course')
            )
            course_choices.extend((course, course) for course in courses)
        self.fields['course'].choices = course_choices
