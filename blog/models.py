from django.db import models
from django.urls import reverse
from django.conf import settings


class Post(models.Model):
    """Modelo para una entrada del blog/noticia.

    Campos:
    - title: título principal
    - subtitle: subtítulo
    - body: contenido de la publicación
    - author: usuario que creó la publicación
    - created: fecha de creación
    - updated: fecha de última edición
    - image: imagen opcional asociada
    """
    title = models.CharField(max_length=200)
    subtitle = models.CharField(max_length=300, blank=True)
    body = models.TextField()
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='posts')
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)
    image = models.ImageField(upload_to='posts/', blank=True, null=True)

    class Meta:
        ordering = ['-created']

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('blog:post_detail', args=[str(self.pk)])
