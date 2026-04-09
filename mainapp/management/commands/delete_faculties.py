from django.core.management.base import BaseCommand
from mainapp.models import Faculty

class Command(BaseCommand):
    help = 'Șterge toate facultatile din baza de date'

    def handle(self, *args, **kwargs):
        count = Faculty.objects.count()
        Faculty.objects.all().delete()
        self.stdout.write(self.style.ERROR(f"Toate facultatile au fost șterse ({count} rânduri)!"))
