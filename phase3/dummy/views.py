from django.shortcuts import render, get_object_or_404
from django.db.models import Q
from .models import Post, Genre, Item
from django.http import HttpResponse
# Create your views here.

def post_list(req):
    query = req.GET.get("q","").strip()
    posts = Post.objects.filter(is_published=True)

    if query:
        posts = posts.filter(
            Q(title__icontains=query) | Q(body__icontains=query)
        )
    context = {
        "posts" : posts.order_by("-created_at"),
        "query" : query,
    }

    return render(req, "dummy/post_list.html", context)

def post_details(req, slug):
    post = get_object_or_404(Post, slug=slug)
    return render(req, "dummy/post_detail.html",{"post":post})

def movie_list(req):
    q = req.GET.get("q", "").strip()
    genre_id = req.GET.get("genre","").strip()

    items = Item.objects.select_related("genre")
    if q:
        items = items.filter(title__icontains=q)
    if genre_id:
        items = items.filter(genre_id= genre_id)

    genres = Genre.objects.order_by("name")
    context = {
        "items" : items, "genres": genres, "q": q, "selected_genre": genre_id
    }
    return render(req, "dummy/movielist.html", context)