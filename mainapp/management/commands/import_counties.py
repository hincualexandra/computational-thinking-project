from django.core.management.base import BaseCommand
from mainapp.models import County
import csv

class Command(BaseCommand):
    help = 'Importă datele de județ din counties.csv'

    def handle(self, *args, **kwargs):
        with open('counties.csv', newline='', encoding='utf-8') as csvfile:
            reader = csv.reader(csvfile)
            imported = 0
            for row in reader:
                if len(row) != 4: continue
                name, average_salary, student_no, unemployment_rate = row
                county, created = County.objects.update_or_create(
                    name=name,
                    defaults={
                        'student_no': int(float(student_no)),
                        'average_salary': float(average_salary),
                        'unemployment_rate': float(unemployment_rate),
                    }
                )
                imported += 1
                self.stdout.write(self.style.SUCCESS(f"{'Adăugat' if created else 'Actualizat'}: {name}"))
            self.stdout.write(self.style.MIGRATE_HEADING(f"Total județe importate: {imported}"))
