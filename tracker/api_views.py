from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response

from .models import Trip
from .serializers import TripSerializer


@api_view(["GET"])
@permission_classes([AllowAny])   # ✅ no login required
def trip_list_api(request):
    trips = Trip.objects.all()     # ✅ remove request.user filter
    serializer = TripSerializer(trips, many=True)
    return Response(serializer.data)