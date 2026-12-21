from django.shortcuts import render, get_object_or_404
from django.db.models import Q
from .models import Post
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