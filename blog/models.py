from django.db import models
from django.urls import reverse
from django.conf import settings
from io import BytesIO
from PIL import Image
from django.core.files.base import ContentFile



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
    # Miniaturas en dos tamaños: small (lista) y medium (detalle)
    thumbnail_small = models.ImageField(upload_to='posts/thumbnails/small/', blank=True, null=True)
    thumbnail_medium = models.ImageField(upload_to='posts/thumbnails/medium/', blank=True, null=True)

    class Meta:
        ordering = ['-created']

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('blog:post_detail', args=[str(self.pk)])

    def save(self, *args, **kwargs):
        """Sobrescribimos save para generar una miniatura cuando se sube/actualiza una imagen.

        Reglas:
        - Si no hay imagen, borrar miniatura.
        - Si hay imagen nueva o no existe miniatura, crear miniatura en formato JPEG.
        """
        # Determinar si la imagen cambió
        try:
            old = Post.objects.get(pk=self.pk)
            image_changed = old.image != self.image
        except Post.DoesNotExist:
            image_changed = bool(self.image)

        # Si no hay imagen, borramos miniaturas existentes
        if not self.image:
            if self.thumbnail_small:
                self.thumbnail_small.delete(save=False)
                self.thumbnail_small = None
            if self.thumbnail_medium:
                self.thumbnail_medium.delete(save=False)
                self.thumbnail_medium = None
            super().save(*args, **kwargs)
            return

        # Crear miniaturas si la imagen cambió o no existen
        if image_changed or not (self.thumbnail_small and self.thumbnail_medium):
            try:
                img = Image.open(self.image)
                # Convertir a RGB para garantizar compatibilidad JPEG
                if img.mode in ("RGBA", "P"):
                    img = img.convert('RGB')

                # Small thumbnail (150x150)
                small = img.copy()
                small.thumbnail((150, 150))
                small_io = BytesIO()
                small.save(small_io, format='JPEG', quality=85)
                base_name = self.image.name.rsplit('/', 1)[-1]
                small_name = f"thumb_small_{base_name.split('.')[0]}.jpg"
                self.thumbnail_small.save(small_name, ContentFile(small_io.getvalue()), save=False)

                # Medium thumbnail (600x600)
                medium = img.copy()
                medium.thumbnail((600, 600))
                med_io = BytesIO()
                medium.save(med_io, format='JPEG', quality=85)
                med_name = f"thumb_med_{base_name.split('.')[0]}.jpg"
                self.thumbnail_medium.save(med_name, ContentFile(med_io.getvalue()), save=False)
            except Exception:
                # No bloquear el guardado si falla la generación de miniaturas
                pass

        super().save(*args, **kwargs)
