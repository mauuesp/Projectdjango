from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, permission_required
from django.http import HttpResponseForbidden
from django.db.models import Q
from .models import Article
from .forms import ArticleForm


# Ver artículos (todos los usuarios logueados)
@login_required
def article_list(request):
    articles = Article.objects.all().order_by('-created_at')
    return render(request, 'blog/article_list.html', {'articles': articles})


# Ver solo mis artículos
@login_required
def my_articles(request):
    articles = Article.objects.filter(author=request.user).order_by('-created_at')
    return render(request, 'blog/article_list.html', {'articles': articles})


# Crear artículo
@permission_required('blog.add_article', raise_exception=True)
def article_create(request):
    if request.method == 'POST':
        form = ArticleForm(request.POST)
        if form.is_valid():
            article = form.save(commit=False)
            article.author = request.user
            article.save()
            return redirect('article_list')
    else:
        form = ArticleForm()

    return render(request, 'blog/article_form.html', {'form': form})


# Editar artículo (solo autor)
@permission_required('blog.change_article', raise_exception=True)
def article_edit(request, pk):
    article = get_object_or_404(Article, pk=pk)

    if article.author != request.user:
        return HttpResponseForbidden("No tienes permiso")

    if request.method == 'POST':
        form = ArticleForm(request.POST, instance=article)
        if form.is_valid():
            form.save()
            return redirect('article_list')
    else:
        form = ArticleForm(instance=article)

    return render(request, 'blog/article_form.html', {'form': form})


# Eliminar artículo (solo autor)
@permission_required('blog.delete_article', raise_exception=True)
def article_delete(request, pk):
    article = get_object_or_404(Article, pk=pk)

    if article.author != request.user:
        return HttpResponseForbidden("No tienes permiso")

    article.delete()
    return redirect('article_list')


# Publicar artículo
@permission_required('blog.publish_article', raise_exception=True)
def article_publish(request, pk):
    article = get_object_or_404(Article, pk=pk)
    article.published = True
    article.save()
    return redirect('article_list')