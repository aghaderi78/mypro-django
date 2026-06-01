from django import forms
from .models import Task

class TaskForm(forms.ModelForm):
    reminder_time = forms.SplitDateTimeField(
        widget=forms.DateTimeInput(
            attrs={'type': 'datetime-local', 'class': 'form-control'},
            format="%Y-%m-%dT%H:%M"
        ),
        required=False,
        label="زمان یادآوری"
    )

    class Meta:
        model = Task
        fields = ['title', 'description', 'reminder_time']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'عنوان کار'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'توضیحات بیشتر...'}),
        }
        labels = {
            'title': 'عنوان کار',
            'description': 'توضیحات',
        }