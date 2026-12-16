from django.shortcuts import render
from django.http import HttpResponse, JsonResponse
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

def five_views(req):
    return HttpResponse('<h1>hello views !</h1>')

def json_string(req):
    mains = [ 
        {
            'name': 'sujith',
            'age': 22
        },
        {
            'name': 'sreeja',
            'age': 22
        }
    ]
    return JsonResponse({'users': mains})

def name(req,na):
    return HttpResponse(f'<h1>hello {na}</h1>')

def number(req, num):
    return HttpResponse(f'<h2>Hello bro your number is {num}</h2>')