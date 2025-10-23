from django.http import HttpResponseRedirect
from django.shortcuts import render, get_object_or_404
from django.urls import reverse
from .models import Question, Choice


def vote(request, question_id):
    # Отримуємо питання або повертаємо 404
    question = get_object_or_404(Question, pk=question_id)

    try:
        # Отримуємо вибраний варіант з POST даних
        selected_choice = question.choice_set.get(pk=request.POST['choice'])
    except (KeyError, Choice.DoesNotExist):
        # Якщо вибір не зроблено або не існує, показуємо форму з помилкою
        return render(request, 'polls/detail.html', {
            'question': question,
            'error_message': "Ви не вибрали варіант.",  # українською
        })
    else:
        # Збільшуємо лічильник голосів і зберігаємо
        selected_choice.votes += 1
        selected_choice.save()

        # Повертаємо перенаправлення на сторінку результатів після POST
        # Це запобігає повторному відправленню форми при оновленні сторінки
        return HttpResponseRedirect(reverse('polls:results', args=(question.id,)))


def results(request, question_id):
    question = get_object_or_404(Question, pk=question_id)
    return render(request, 'polls/results.html', {'question': question})


def detail(request, question_id):
    question = get_object_or_404(Question, pk=question_id)
    return render(request, 'polls/detail.html', {'question': question})