# forms.py
from django import forms
from .models import Sight

class SightForm(forms.ModelForm):
    class Meta:
        model = Sight
        fields = [
            'name',
            'description',
            'type',
            'rating',
            'address',
            'year_built',
            'entrance_fee',
            'visitors_per_year',
            'image'  # ДОБАВИЛИ ПОЛЕ ДЛЯ ИЗОБРАЖЕНИЯ
        ]
        widgets = {
            'description': forms.Textarea(attrs={
                'rows': 4,
                'class': 'form-control',
                'placeholder': 'Подробное описание достопримечательности'
            }),
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Введите название достопримечательности'
            }),
            'address': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Полный адрес'
            }),
            'type': forms.Select(attrs={'class': 'form-select'}),
            'rating': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': '0',
                'max': '5',
                'step': '0.1',
                'placeholder': '0-5'
            }),
            'year_built': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Например: 1500'
            }),
            'entrance_fee': forms.NumberInput(attrs={
                'class': 'form-control',
                'step': '0.01'
            }),
            'visitors_per_year': forms.NumberInput(attrs={'class': 'form-control'}),
            'image': forms.FileInput(attrs={'class': 'form-control'}),
        }
        help_texts = {
            'rating': 'Оценка от 0 до 5',
            'entrance_fee': 'Укажите 0, если вход бесплатный',
            'image': 'Загрузите изображение достопримечательности (рекомендуется 800x600px)',
        }