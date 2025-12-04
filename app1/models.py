from django.db import models

# Create your models here.
class AddStudent(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    course = models.CharField(max_length=50)
    join_date = models.DateField()

    def __str__(self):
        return self.name
