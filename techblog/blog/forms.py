from django import forms
from django.forms import formset_factory, BaseFormSet


# Припустимо, що твоя форма для пісні виглядає так:
class SongForm(forms.Form):
    title = forms.CharField(max_length=200, label="Назва пісні")
    artist = forms.CharField(max_length=200, label="Виконавець")


# Базовий клас для formset
class BaseSongFormSet(BaseFormSet):
    def clean(self):
        """Перевіряємо, що немає дублікатів назв пісень"""
        if any(self.errors):
            return  # Якщо вже є помилки в окремих формах, пропускаємо чистку


        titles = []
        for form in self.forms:
            if form.cleaned_data:
                title = form.cleaned_data.get('title')
                if title in titles:
                    raise forms.ValidationError(
                        "Назви пісень не можуть повторюватися!"
                    )
                titles.append(title)


# Створюємо FormSet з трьома початковими формами
SongFormSet = formset_factory(SongForm, formset=BaseSongFormSet, extra=3)