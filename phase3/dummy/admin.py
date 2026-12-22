from django.contrib import admin
from .models import Post, Item
# Register your models here.

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ["title", "is_published", "created_at"]
    search_fields = ["title"]
    list_filter = [ "is_published", "created_at"]

@admin.register(Item)
class ItemAdmin(admin.ModelAdmin):
    list_display = ("title", "genre", "kind", "year")
    list_filter = ("kind","year")
    search_fields = ("title",)
