from django import forms
from .models import Project

class ProjectForm(forms.ModelForm):

    class Meta:

        model = Project

        fields = [
            'title',
            'description',
            'color',
            'start_date',
            'due_date',
            'status'
        ]

        widgets = {

            'title': forms.TextInput(attrs={
                'class':'form-control',
                'placeholder':'Project Title'
            }),

            'description': forms.Textarea(attrs={
                'class':'form-control',
                'rows':4
            }),

            'color': forms.TextInput(attrs={
                'type':'color',
                'class':'form-control form-control-color'
            }),

            'start_date': forms.DateInput(attrs={
                'type':'date',
                'class':'form-control'
            }),

            'due_date': forms.DateInput(attrs={
                'type':'date',
                'class':'form-control'
            }),

            'status': forms.Select(attrs={
                'class':'form-select'
            })

        }

from django import forms
from .models import Task

class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = [
            "title",
            "description",
            "status",
            "priority",
            "due_date",
        ]