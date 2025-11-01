from rest_framework import serializers
from .models import MaggieItem

class MaggieItemSerializer(serializers.ModelSerializer):
    class Meta:
        model=MaggieItem
        fields=['id','name','flavor','quantity','price']

        