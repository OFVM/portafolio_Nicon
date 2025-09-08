from django.core.management.base import BaseCommand
from django.core.management import call_command
from django.db import connection

class Command(BaseCommand):
    help = "Carga datos de demo (estudiantes y proyectos) desde fixtures.json"

    def handle(self, *args, **options):
        self.stdout.write(self.style.WARNING("Aplicando migraciones..."))
        call_command('makemigrations', 'portafolio', interactive=False, verbosity=0)
        call_command('migrate', interactive=False, verbosity=0)
        self.stdout.write(self.style.WARNING("Cargando fixtures..."))
        call_command('loaddata', 'fixtures.json')
        self.stdout.write(self.style.SUCCESS("Datos de demo cargados correctamente."))
