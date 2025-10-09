from rest_framework import serializers
from .models import Mushroom

class MushroomSerializer(serializers.ModelSerializer):
    class Meta:
        model = Mushroom
        fields = '__all__'