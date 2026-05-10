from django.shortcuts import render, redirect,get_object_or_404
from .models import Trip
from .forms import TripForm, ExpenseForm
from django.http import HttpResponse
from openpyxl import Workbook
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle
from reportlab.platypus import Paragraph, Spacer
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.db.models import Sum
from django.db.models.functions import TruncMonth
from django.contrib.auth.models import Group

@login_required
def dashboard(request):

    if is_admin(request.user):
        trips = Trip.objects.all()
    else:
        trips = Trip.objects.filter(user=request.user)

    total_income = sum(t.income for t in trips)
    total_expenses = sum(t.total_expenses() for t in trips)
    total_profit = total_income - total_expenses

    trend_labels, trend_data = monthly_trend(trips)

    context = {
        "trips": trips,
        "trip_count": trips.count(),
        "total_income": total_income,
        "total_expenses": total_expenses,
        "total_profit": total_profit,

        "chart_labels": ["Income", "Expenses", "Profit"],
        "chart_data": [total_income, total_expenses, total_profit],

        "trend_labels": trend_labels,
        "trend_data": trend_data,

        "recent_trips": trips.order_by("-created_at")[:5],
    }

    return render(request, "tracker/dashboard.html", context)

@login_required
def dashboard_redirect(request):

    if request.user.groups.filter(name="Admin").exists():
        return redirect("admin_dashboard")

    return redirect("driver_dashboard")

@login_required
def admin_dashboard(request):

    if not request.user.groups.filter(name="Admin").exists():
        return HttpResponse("Unauthorized", status=403)

    trips = Trip.objects.all()

    total_income = sum(t.income for t in trips)
    total_expenses = sum(t.total_expenses() for t in trips)

    return render(request, "tracker/admin_dashboard.html", {
        "trips": trips,
        "total_income": total_income,
        "total_expenses": total_expenses,
        "total_profit": total_income - total_expenses,
    })

@login_required
def driver_dashboard(request):

    trips = Trip.objects.filter(user=request.user)

    total_income = sum(t.income for t in trips)
    total_expenses = sum(t.total_expenses() for t in trips)

    return render(request, "tracker/driver_dashboard.html", {
        "trips": trips,
        "total_income": total_income,
        "total_expenses": total_expenses,
        "total_profit": total_income - total_expenses,
    })

@login_required
def create_trip(request):
    if request.method == "POST":
        form = TripForm(request.POST)
        if form.is_valid():
            trip = form.save(commit=False)
            trip.user = request.user
            trip.save()
            return redirect("dashboard")
    else:
        form = TripForm()

    return render(request, "tracker/create_trip.html", {"form": form})

@login_required
def trip_detail(request, trip_id):
    trip = get_object_or_404(
    Trip,
    id=trip_id,
    user=request.user
)
    if not request.user.groups.filter(name="Admin").exists():
        if trip.user != request.user:
            return HttpResponse("Not allowed", status=403)
    expenses = trip.expense_set.all()

    if request.method == "POST":
        form = ExpenseForm(request.POST)
        if form.is_valid():
            expense = form.save(commit=False)
            expense.trip = trip
            expense.save()
            return redirect("trip_detail", trip_id=trip.id)
    else:
        form = ExpenseForm()

    context = {
        "trip": trip,
        "expenses": expenses,
        "form": form,
    }

    return render(request, "tracker/trip_detail.html", context)

def monthly_trend(trips):

    data = (
        trips.annotate(month=TruncMonth("created_at"))
        .values("month")
        .annotate(income=Sum("income"))
        .order_by("month")
    )

    labels = []
    values = []

    for item in data:
        labels.append(item["month"].strftime("%b %Y"))
        values.append(float(item["income"] or 0))

    return labels, values

@login_required
def export_excel(request):

    if is_admin(request.user):
        trips = Trip.objects.all()
    else:
        trips = Trip.objects.filter(user=request.user)

    workbook = Workbook()
    sheet = workbook.active
    sheet.title = "Trip Report"

    # Header row
    sheet.append([
        "Truck No",
        "Source",
        "Destination",
        "Customer",
        "Income",
        "Expenses",
        "Profit",
    ])

    # Data rows
    for trip in trips:
        sheet.append([
            trip.truck_no,
            trip.source,
            trip.destination,
            trip.customer,
            float(trip.income),
            float(trip.total_expenses()),
            float(trip.profit()),
        ])

    response = HttpResponse(
        content_type=(
            "application/vnd.openxmlformats-officedocument."
            "spreadsheetml.sheet"
        )
    )
    response["Content-Disposition"] = (
        'attachment; filename="trip_report.xlsx"'
    )

    workbook.save(response)
    return response


@login_required
def export_pdf(request):

    if is_admin(request.user):
        trips = Trip.objects.all()
    else:
        trips = Trip.objects.filter(user=request.user)

    response = HttpResponse(content_type="application/pdf")
    response["Content-Disposition"] = 'attachment; filename="trip_report.pdf"'

    doc = SimpleDocTemplate(response, pagesize=A4)

    elements = []
    styles = getSampleStyleSheet()

    elements.append(Paragraph("Transporter Expense Report", styles["Title"]))
    elements.append(Spacer(1, 12))

    data = [
        [
            "Truck No",
            "Route",
            "Customer",
            "Income",
            "Expenses",
            "Profit",
        ]
    ]

    for trip in trips:
        data.append([
            trip.truck_no,
            f"{trip.source} → {trip.destination}",
            trip.customer,
            f"₹{trip.income}",
            f"₹{trip.total_expenses()}",
            f"₹{trip.profit()}",
        ])

    table = Table(data)

    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
        ("GRID", (0, 0), (-1, -1), 1, colors.black),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ]))

    elements.append(table)
    doc.build(elements)

    return response

def signup(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()

            # default role = Driver
            driver_group = Group.objects.get(name="Driver")
            user.groups.add(driver_group)

            login(request, user)
            return redirect("dashboard")
    else:
        form = UserCreationForm()

    return render(request, "registration/signup.html", {"form": form})

def is_admin(user):
    return user.groups.filter(name="Admin").exists()

def is_driver(user):
    return user.groups.filter(name="Driver").exists()