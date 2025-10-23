from django import forms

class QuestionForm(forms.Form):
    question_text = forms.CharField(
        label="Текст питання",
        max_length=200,
        widget=forms.TextInput(attrs={
            'placeholder': 'Введіть питання',
            'class': 'form-control'
        })
    )
    pub_date = forms.DateTimeField(
        label="Дата публікації",
        widget=forms.DateTimeInput(attrs={
            'type': 'datetime-local',
            'class': 'form-control'
        })
    )


class ChoiceForm(forms.Form):
    question = forms.IntegerField(
        label="ID питання",
        widget=forms.NumberInput(attrs={'class': 'form-control'})
    )
    choice_text = forms.CharField(
        label="Варіант відповіді",
        max_length=200,
        widget=forms.TextInput(attrs={
            'placeholder': 'Введіть варіант відповіді',
            'class': 'form-control'
        })
    )
    votes = forms.IntegerField(
        label="Кількість голосів",
        initial=0,
        widget=forms.NumberInput(attrs={'class': 'form-control'})
    )
