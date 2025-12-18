from django import forms
from .models import Todo

class TodoForm(forms.ModelForm):
    class Meta:
        model = Todo
        fields = ['title', 'content']
        widgets = {
            'title': forms.TextInput(attrs={'size': 50}),
            'content': forms.Textarea(attrs={'rows': 10, 'cols': 50}),
        }