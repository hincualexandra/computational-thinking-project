from django.core.management.base import BaseCommand
from mainapp.models import University

class Command(BaseCommand):
    help = 'Șterge toate universitățile din baza de date'

    def handle(self, *args, **kwargs):
        count = University.objects.count()
        University.objects.all().delete()
        self.stdout.write(self.style.ERROR(f"Toate universitățile au fost șterse ({count} rânduri)!"))
