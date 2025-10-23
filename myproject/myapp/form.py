from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User


class ExtendedUserCreationForm(UserCreationForm):
    email = forms.EmailField(
        required=True,
        label="Електронна пошта",
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'example@email.com'
        })
    )

    first_name = forms.CharField(
        max_length=30,
        required=True,
        label="Ім'я",
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': "Введіть ваше ім'я"
        })
    )

    last_name = forms.CharField(
        max_length=30,
        required=True,
        label="Прізвище",
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': "Введіть ваше прізвище"
        })
    )

    birthday = forms.DateTimeField()
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['password1'].widget.attrs.update({'class': 'form-control', 'placeholder': 'Введіть пароль'})

        self.fields["password1"].min_length.update(8)
        self.fields['password2'].widget.attrs.update({'class': 'form-control', 'placeholder': 'Підтвердіть пароль'})


    def clean_email(self):
        """Валідація email"""
        email = self.cleaned_data.get('email')
        if not email:
            return email

        # Перевіряємо унікальність
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError("Користувач з таким email вже існує!")

        # Заборонені тестові домени
        if email.lower().endswith('@test.com'):
            raise forms.ValidationError("Тестові email адреси заборонені")

        return email



    def clean_first_name(self):
        """Валідація імені"""
        first_name = self.cleaned_data.get('first_name')
        if not first_name:
            return first_name

        if not first_name.isalpha():
            raise forms.ValidationError("Ім'я має містити тільки букви")
        if len(first_name) < 2:
            raise forms.ValidationError("Ім'я має містити мінімум 2 символи")

        return first_name.title()  # Перша літера велика



    def clean(self):
        """Загальна валідація форми"""
        cleaned_data = super().clean()
        first_name = cleaned_data.get('first_name')
        username = cleaned_data.get('username')

        # Логін не може співпадати з ім'ям
        if first_name and username and first_name.lower() == username.lower():
            raise forms.ValidationError("Логін не може співпадати з ім'ям")

        return cleaned_data