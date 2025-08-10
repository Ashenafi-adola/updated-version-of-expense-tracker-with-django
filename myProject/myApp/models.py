from django.db import models

# Create your models here.
class Expense(models.Model):
    category = models.CharField(max_length=255)
    amount = models.DecimalField(max_digits=6, decimal_places=2)
    Date = models.DateField()

    def __str__(self):
        return f"category = {self.category} \namount = {self.amount} \ndate = {self.Date}"