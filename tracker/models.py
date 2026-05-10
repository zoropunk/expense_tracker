from django.db import models
from django.contrib.auth.models import User

class Trip(models.Model):
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )
    title = models.CharField(max_length=100)

    truck_no = models.CharField(max_length=50)
    source = models.CharField(max_length=100)
    destination = models.CharField(max_length=100)
    customer = models.CharField(max_length=100)
    income = models.DecimalField(max_digits=10, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)

    # existing methods...

    def total_expenses(self):
        total = 0
        for expense in self.expense_set.all():
            total += expense.amount
        return total

    def profit(self):
        return self.income - self.total_expenses()

    def __str__(self):
        return f"{self.truck_no} - {self.source} to {self.destination}"


class Expense(models.Model):
    trip = models.ForeignKey(Trip, on_delete=models.CASCADE)
    expense_type = models.CharField(max_length=100)
    amount = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.expense_type} - ₹{self.amount}"