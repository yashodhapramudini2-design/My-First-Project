from django import forms

from .models import Note


class NoteForm(forms.ModelForm):
    tags = forms.CharField(required=False, help_text='Separate tags with commas.')

    class Meta:
        model = Note
        fields = ('title', 'content', 'course')
        widgets = {'content': forms.Textarea()}

    def clean_tags(self):
        value = self.cleaned_data['tags']
        for raw_name in value.split(','):
            name = raw_name.strip()
            if name and len(name) > 100:
                raise forms.ValidationError(
                    'Each tag must be 100 characters or fewer.'
                )
        return value
