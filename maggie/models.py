from django.db import models

# Create your models here.
class MaggieItem(models.Model):
    name =models.CharField(max_length=100)
    flavor=models.CharField(max_length=100)
    quantity=models.IntegerField()
    price=models.FloatField()

    def __str__(self):
        return self.name
    
