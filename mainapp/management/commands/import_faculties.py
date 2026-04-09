from django.core.management.base import BaseCommand
from mainapp.models import University, Faculty
import csv

class Command(BaseCommand):
    help = 'Importă facultățile din faculties.csv'

    def handle(self, *args, **kwargs):
        with open('faculties.csv', newline='', encoding='utf-8') as csvfile:
            reader = csv.reader(csvfile)
            imported = 0
            for row in reader:
                if len(row) != 3:
                    continue
                faculty_name, university_name, majors_raw = row
                try:
                    university = University.objects.get(name=university_name.strip())
                except University.DoesNotExist:
                    self.stdout.write(self.style.WARNING(
                        f"Universitatea '{university_name}' nu există! Facultatea '{faculty_name}' SKIP."
                    ))
                    continue
                majors = majors_raw.strip().replace('|', ',')
                faculty, created = Faculty.objects.update_or_create(
                    name=faculty_name.strip(),
                    university=university,
                    defaults={
                        'majors': majors
                    }
                )
                imported += 1
                self.stdout.write(self.style.SUCCESS(
                    f"{'Adăugat' if created else 'Actualizat'}: {faculty.name} ({university.name})"
                ))
            self.stdout.write(self.style.MIGRATE_HEADING(
                f"Total facultăți importate: {imported}"
            ))
