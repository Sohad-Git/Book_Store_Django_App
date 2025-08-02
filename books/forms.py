from django import forms
from .models import Book
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = ['title', 'author', 'year', 'rating', 'description']
        widgets = {
            'title': forms.TextInput(attrs={'style': 'width: 100%; padding: 8px;'}),
            'author': forms.TextInput(attrs={'style': 'width: 100%; padding: 8px;'}),
            'year': forms.NumberInput(attrs={'style': 'width: 100%; padding: 8px;'}),
            'rating': forms.NumberInput(attrs={'style': 'width: 100%; padding: 8px;'}),
            'description': forms.Textarea(attrs={'rows': 5, 'style': 'width: 100%; padding: 8px;'}),
        }

class RegisterForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username', 'password1', 'password2']

class LoginForm(forms.Form):
    username = forms.CharField()
    password = forms.CharField(widget=forms.PasswordInput)
