from django.db import models

class County(models.Model):
    name = models.CharField(max_length=100, unique=True)
    student_no = models.IntegerField(default=0)

    unemployment_rate = models.DecimalField(
        max_digits=5,      # Permite numere gen 100.00
        decimal_places=2,  
        null=True,
        blank=True
    )
    average_salary = models.DecimalField(
        max_digits=8,      
        decimal_places=2,  
        null=True,
        blank=True
    )

    def __str__(self):
        return f"{self.name}: {self.student_no}"
    
class University(models.Model):
    name = models.CharField(max_length=200) 
    private = models.BooleanField()
    county = models.ForeignKey(
        County, 
        on_delete=models.CASCADE,
        related_name='universities'
    )

    def __str__(self):
        return f"{self.name} ({self.county.name})"
    
class Faculty(models.Model):
    name = models.CharField(max_length=200)
    university = models.ForeignKey(
        University, 
        on_delete=models.CASCADE,
        related_name='faculties'
    )
    majors = models.TextField(
        help_text="List of majors offered by the faculty, separated by commas."
    )
    def __str__(self):
        return f"{self.name} ({self.university.name})"