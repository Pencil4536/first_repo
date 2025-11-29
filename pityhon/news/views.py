from django.shortcuts import render, redirect, get_object_or_404
from .models import Articles
from .forms import ArticlesForm, ReviewForm

def news_home(request):
    news = Articles.objects.order_by('title')
    return render(request, 'news/news_home.html', {'news': news})


def create(request):
    error = ''  # ← создаём переменную заранее (иначе ошибка)
    
    if request.method == 'POST':
        form = ArticlesForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
        else:
            error = 'Форма была неверной'
    else:
        form = ArticlesForm()  # ← создаём пустую форму при открытии страницы

    data = {
        'form': form,
        'error': error
    }
    return render(request, 'news/create.html', data)

def article_detail(request, pk):
    error = ''
    article = get_object_or_404(Articles, id=pk)
    reviews_list = article.reviews.all()
    if request.method == 'POST':
        review_form = ReviewForm(request.POST)
        if review_form.is_valid():
            new_review = review_form.save(commit=False)
            new_review.article = article
            new_review.save()
            return redirect('article_detail', pk=pk)
    else:
        review_form = ReviewForm()

    data = {
        'article': article,
        'reviews_list': reviews_list,
        'review_form': review_form
    }
    return render(request, 'news/detail.html', data)

