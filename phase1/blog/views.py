from django.shortcuts import render
from django.http import HttpResponse
from .models import Post

posts = [
    {
        'author':'sujith kumar gavathakatla',
        'title' : 'how to cultivate to golden core',
        'date': '19th sept 2019'
    },
    {
        'author':'sreeja',
        'title' : 'how to break a thought',
        'date': '17th march 2022'
    }
]

def home(req):
    context = {
        'posts': Post.objects.all(),
        'title': 'A hello by sujith kumar'
    }
    return render(req, 'blog/home.html', context, )


def about(r):
    return render(r, 'blog/about.html')