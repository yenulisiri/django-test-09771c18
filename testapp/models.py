from django.db import models
from django.contrib.auth.models import User


class Calculation(models.Model):
    """
    Stores a calculation operation and its result.  No persistence is required
    but storing the history could be a future enhancement.
    """
    operation = models.CharField(max_length=20, blank=True, null=True)
    num1 = models.FloatField(default=0.0)
    num2 = models.FloatField(default=0.0)
    result = models.FloatField(default=0.0)

    def __str__(self):
        return f"{self.operation}: {self.num1} {self.operation} {self.num2} = {self.result}"