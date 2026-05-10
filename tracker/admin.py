from django.contrib import admin
from .models import Trip, Expense


class ExpenseInline(admin.TabularInline):
    model = Expense
    extra = 1


@admin.register(Trip)
class TripAdmin(admin.ModelAdmin):
    list_display = (
        "truck_no",
        "source",
        "destination",
        "customer",
        "income",
        "created_at",
    )
    inlines = [ExpenseInline]


@admin.register(Expense)
class ExpenseAdmin(admin.ModelAdmin):
    list_display = (
        "trip",
        "expense_type",
        "amount",
    )