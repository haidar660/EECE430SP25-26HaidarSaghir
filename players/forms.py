from django import forms
from .models import VolleyPlayer


class VolleyPlayerForm(forms.ModelForm):
    class Meta:
        model = VolleyPlayer
        fields = ['name', 'date_joined', 'position', 'salary', 'contact_person']
        widgets = {
            'date_joined': forms.DateInput(attrs={'type': 'date'}),
        }
