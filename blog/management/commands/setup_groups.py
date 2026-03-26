from django.core.management.base import BaseCommand
from django.contrib.auth.models import Group, Permission
from django.contrib.contenttypes.models import ContentType
from blog.models import Article

class Command(BaseCommand):
    def handle(self, *args, **kwargs):
        ct = ContentType.objects.get_for_model(Article)

        # Lector
        lector, _ = Group.objects.get_or_create(name='Lector')
        lector.permissions.set([
            Permission.objects.get(codename='view_article', content_type=ct),
        ])

        # Escritor
        escritor, _ = Group.objects.get_or_create(name='Escritor')
        escritor.permissions.set([
            Permission.objects.get(codename='view_article', content_type=ct),
            Permission.objects.get(codename='add_article', content_type=ct),
            Permission.objects.get(codename='change_article', content_type=ct),
        ])

        # Editor
        editor, _ = Group.objects.get_or_create(name='Editor')
        editor.permissions.set([
            Permission.objects.get(codename='view_article', content_type=ct),
            Permission.objects.get(codename='add_article', content_type=ct),
            Permission.objects.get(codename='change_article', content_type=ct),
            Permission.objects.get(codename='delete_article', content_type=ct),
            Permission.objects.get(codename='publish_article', content_type=ct),
        ])

        print("Grupos creados correctamente")