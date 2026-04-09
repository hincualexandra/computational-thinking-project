from django.core.management.base import BaseCommand
from mainapp.models import University, County
import csv

class Command(BaseCommand):
    help = 'Importă universitățile din universities.csv'

    def handle(self, *args, **kwargs):
        with open('universities.csv', newline='', encoding='utf-8') as csvfile:
            reader = csv.reader(csvfile)
            imported = 0
            for row in reader:
                if len(row) != 3:
                    continue
                name, tip, county_name = row
                # Conversie "private/stat" la Boolean
                private = True if tip.strip().lower() == "privata" else False
                try:
                    county = County.objects.get(name=county_name.strip())
                except County.DoesNotExist:
                    self.stdout.write(self.style.WARNING(f"Județul '{county_name}' nu există! Universitatea '{name}' SKIP."))
                    continue
                university, created = University.objects.update_or_create(
                    name=name.strip(),
                    county=county,
                    defaults={
                        'private': private,
                    }
                )
                imported += 1
                self.stdout.write(self.style.SUCCESS(f"{'Adăugat' if created else 'Actualizat'}: {university.name}"))
            self.stdout.write(self.style.MIGRATE_HEADING(f"Total universități importate: {imported}"))
