
from django.shortcuts import render, get_object_or_404
from django.http import HttpResponseRedirect
from django.urls import reverse
from .models import Question, Choice


def home(request):
    questions = Question.objects.all()
    return render(request, 'home/index.html', {
        'questions': questions
    })


def detail(request, question_id):
    question = get_object_or_404(Question, pk=question_id)
    return render(request, 'home/detail.html', {
        'question': question
    })


def vote(request, question_id):
    question = get_object_or_404(Question, pk=question_id)

    if request.method == "POST":
        choice_id = request.POST.get('choice')

        choice = get_object_or_404(
            Choice,
            pk=choice_id,
            question=question
        )

        choice.votes += 1
        choice.save()

        return HttpResponseRedirect(
            reverse('results', args=(question.id,))
        )

    return HttpResponseRedirect(
        reverse('detail', args=(question.id,))
    )


def results(request, question_id):
    question = get_object_or_404(Question, pk=question_id)
    return render(request, 'home/results.html', {
        'question': question
    })