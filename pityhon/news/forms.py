from .models import Articles, Review
from django.forms import ModelForm, TextInput, DateTimeInput, Textarea

class ArticlesForm(ModelForm):
    class Meta:
        model = Articles
        fields = ['title', 'anons', 'full_text', 'date']

        widgets = {
            "title": TextInput(attrs={
                'class': 'form-control',
                'placeholder': "Название статьи"
            }),
            "anons": TextInput(attrs={
                'class': 'form-control',
                'placeholder': "Анонс статьи"
            }),
            "full_text": Textarea(attrs={
                'class': 'form-control',
                'placeholder': "Текст статьи"
            }),
            "date": DateTimeInput(attrs={
                'class': 'form-control',
                'type': 'datetime-local'
            }),
        }

class ReviewForm(ModelForm):
    class Meta:
        model = Review
        fields = ['author_name', 'message']
        widgets = {
            "author_name": TextInput(attrs={
                'class': 'form-control',
                'placeholder': "Имя:"
            }),
            "message": TextInput(attrs={
                'class': 'form-control',
                'placeholder': "Комментарий"
            })
        }