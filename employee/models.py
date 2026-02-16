from django.db import models

class Employee(models.Model):
    name = models.CharField(max_length=100)
    mobile = models.CharField(max_length=15)
    emp_code = models.CharField(max_length=20)
    position = models.CharField(max_length=50)

    def __str__(self):
        return self.name