from .models import Recipe
from django.forms import ModelForm
from django import forms
from django.forms import ClearableFileInput

class EditRecipeForm(ModelForm):

    class Meta:

        model = Recipe
        fields = '__all__'

        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'servings': forms.TextInput(attrs={'class': 'form-control'}),
            'ingredients': forms.TextInput(attrs={'class': 'form-control'}),
            'cooking_time': forms.TextInput(attrs={'class': 'form-control'}),
            'food_size': forms.Select(choices=Recipe._meta.get_field('food_size').choices),
            'image': ClearableFileInput(attrs={'class': 'form-control'}),
        }

