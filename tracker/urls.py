from django.urls import path
from . import views
from . import views, api_views

urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    path("signup/", views.signup, name="signup"),
    path("create-trip/", views.create_trip, name="create_trip"),
    path("trip/<int:trip_id>/", views.trip_detail, name="trip_detail"),
    path("export/excel/", views.export_excel, name="export_excel"),
    path("export/pdf/", views.export_pdf, name="export_pdf"),
    path("admin-dashboard/", views.admin_dashboard, name="admin-dashboard"),
    path("driver-dashboard/", views.driver_dashboard, name="driver-dashboard"),
    path("api/trips/", api_views.trip_list_api, name="api_trips")
]