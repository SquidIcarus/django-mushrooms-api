from rest_framework.views import APIView # this imports rest_frameworks APIView that we'll use to extend to our custom view
from rest_framework.response import Response # Response gives us a way of sending a http response to the user making the request, passing back data and other information
from rest_framework import status # status gives us a list of official/possible response codes

from .models import Mushroom
from .serializers import MushroomSerializer

# Create your views here.

class MushroomListView(APIView):

    def get(self, request):
        mushrooms = Mushroom.objects.all()  # Query the database for all Mushroom records
        serialized_mushrooms = MushroomSerializer(mushrooms, many=True)  # Serialize the data
        return Response(serialized_mushrooms.data, status=status.HTTP_200_OK)  # Return the serialized data in the response

    