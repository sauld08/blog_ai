from django.core.management.base import BaseCommand
from blog.models import Post


class Command(BaseCommand):
    help = 'Regenera miniaturas para posts que tienen imagen pero no thumbnail (o con --force para forzar).'

    def add_arguments(self, parser):
        parser.add_argument('--force', action='store_true', help='Forzar regeneración aunque ya haya thumbnail')

    def handle(self, *args, **options):
        force = options['force']
        qs = Post.objects.exclude(image='')
        total = qs.count()
        self.stdout.write(f'Procesando {total} posts...')
        processed = 0
        for post in qs:
            if post.image and (force or not post.thumbnail):
                # Llamamos al save() del modelo para regenerar la miniatura
                post.save()
                processed += 1
                self.stdout.write(f'  Regenerado thumbnail para Post id={post.pk}')

        self.stdout.write(self.style.SUCCESS(f'Listo. Regeneradas {processed} miniaturas.'))
