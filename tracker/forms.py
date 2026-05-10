from django import forms
from .models import Trip, Expense


class TripForm(forms.ModelForm):
    class Meta:
        model = Trip
        fields = [
            "truck_no",
            "source",
            "destination",
            "customer",
            "income",
        ]

class ExpenseForm(forms.ModelForm):
    class Meta:
        model = Expense
        fields = [
            "expense_type",
            "amount",
        ]