from django.shortcuts import render

from .models import Article


def archive(request):
    posts = Article.objects.select_related('author').order_by('-created_date', '-pk')
    return render(request, 'archive.html', {'posts': posts})
