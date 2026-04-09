from django.core.management.base import BaseCommand
from mainapp.models import County

class Command(BaseCommand):
    help = 'Șterge toate județele din baza de date'

    def handle(self, *args, **kwargs):
        count = County.objects.count()
        County.objects.all().delete()
        self.stdout.write(self.style.ERROR(f"Toate județele au fost șterse ({count} rânduri)!"))
