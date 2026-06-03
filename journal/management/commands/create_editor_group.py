from django.core.management.base import BaseCommand
from django.contrib.auth.models import Group, Permission
from django.contrib.contenttypes.models import ContentType
from journal.models import JournalEntry


class Command(BaseCommand):
    help = 'Cria o grupo "Editor" com permissões de leitura em entradas de journal'

    def handle(self, *args, **options):
        # Criar ou obter o grupo "Editor"
        group, created = Group.objects.get_or_create(name='Editor')
        
        if created:
            self.stdout.write(
                self.style.SUCCESS('Grupo "Editor" criado com sucesso!')
            )
        else:
            self.stdout.write(
                self.style.WARNING('Grupo "Editor" já existe.')
            )
        
        # Obter as permissões de visualização (view) para JournalEntry
        content_type = ContentType.objects.get_for_model(JournalEntry)
        view_permission = Permission.objects.get(
            content_type=content_type,
            codename='view_journalentry'
        )
        
        # Adicionar permissão ao grupo
        group.permissions.add(view_permission)
        
        self.stdout.write(
            self.style.SUCCESS('Permissão de visualização adicionada ao grupo "Editor".')
        )
