from django import forms


class ProjectForm(forms.Form):
    title = forms.CharField(max_length=200, label="Назва", attrs={"placeholder": "Назва"})
    description = forms.TextField(max_length=200, label="Опис", attrs={"placeholder": "Опис"})



class BlogPostForm(forms.Form):
    title = forms.CharField(max_length=200, label="Назва", attrs={"placeholder": "Назва"})
    description = forms.TextField(max_length=200, label="Опис", attrs={"placeholder": "Опис"})
    category = forms.CharField(null=True, label="Категорія", attrs={"placeholder": "Категорія"})
    is_published = forms.BooleanField(default=True, label="Чи опублікований", attrs={"placeholder": "Чи опублікований"})
    created_at = forms.DateTimeField(auto_now_add=True, label="Час створення", attrs={"placeholder": "Час створення"})
    views = forms.IntegerField(default=0, label="Перегляди", attrs={"placeholder": "Перегляди"})
    likes = forms.IntegerField(default=00, label="Лайки", attrs={"placeholder": "Лайки"})



class ServicesForm(forms.Form):
    name = forms.CharField(max_length=200, label="Ім'я", attrs={"placeholder": "Ім'я"})
    email = forms.EmailField(
        required=True,
        label="Електронна пошта",
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'example@email.com'
        })
    )
    project_name = forms.CharField(max_length=200, label="Назва проєкту", attrs={"placeholder": "Назва проєкту"})
    budjet = forms.IntegerField(default=0, label="Бюджет", attrs={"placeholder": "Бюджет"})
    description = forms.TextField(max_length=200, label="Опис", attrs={"placeholder": "Опис"})











