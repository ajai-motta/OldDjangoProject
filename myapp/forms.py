from django import forms
from .models import Botanics

class BotanicsForm(forms.ModelForm):
    class Meta:
        model = Botanics
        fields = '__all__'

class SearchForm(forms.Form):
    query = forms.CharField(label='Search', max_length=100)
