from django.db import models

# Create your models here.


from django.db import models

class Student(models.Model):
    TECHNOLOGY_CHOICES = (
        ("python", "Python"),
        ("django", "Django"),
        ("javascript", "JavaScript"),
        ("react", "React"),
    )

    name = models.CharField(max_length=100)
    mobile = models.CharField(max_length=15)
    education = models.CharField(max_length=100)
    technology = models.CharField(max_length=50, choices=TECHNOLOGY_CHOICES)
    address = models.TextField()

    def _str_(self):
        return self.name