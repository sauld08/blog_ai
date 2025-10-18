from django.contrib import admin
from .models import Post


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'created', 'updated')
    search_fields = ('title', 'subtitle', 'body')
    list_filter = ('created', 'author')
