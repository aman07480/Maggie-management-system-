from django.shortcuts import render
from rest_framework import viewsets
from .models import MaggieItem
from .serializer import MaggieItemSerializer
from rest_framework.generics import GenericAPIView
from rest_framework.response import Response
from rest_framework import status

# Create your views here.
# update maggie item
class MaggieItemUpdateData(GenericAPIView):
    def post(self, request):
        try:
            serializer=MaggieItemSerializer(data = request.data)
            if serializer.is_valid():
                serializer.save()
                return Response({'Message':'Maggie Item Updated Successfully'},status=status.HTTP_201_CREATED)
            return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
        
        except Exception as e:
            return Response({'Message':'Something Went Wrong','Error':str(e)},status=status.HTTP_500_INTERNAL_SERVER_ERROR)

# to get all data
class MaggieItemViewSet(GenericAPIView):
    def get(self, request):
        try:
            maggie_items = MaggieItem.objects.all()
            serializer = MaggieItemSerializer(maggie_items, many=True)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({'Message':'Something Went Wrong','Error':str(e)},status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        
# to get single data
class MaggieItemDetailViewSet(GenericAPIView):
    def get(self, request, pk):
        try:
            maggie_item = MaggieItem.objects.get(pk=pk)
            serializer = MaggieItemSerializer(maggie_item)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except MaggieItem.DoesNotExist:
            return Response({'Message':'Maggie Item Not Found'},status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response({'Message':'Something Went Wrong','Error':str(e)},status=status.HTTP_500_INTERNAL_SERVER_ERROR) 

# to delete maggie item
class MaggieItemDeleteViewSet(GenericAPIView):
    def delete(self, request, pk):
        try:
            maggie_item = MaggieItem.objects.get(pk=pk)
            maggie_item.delete()
            return Response({'Message':'Maggie Item Deleted Successfully'},status=status.HTTP_200_OK)
        except MaggieItem.DoesNotExist:
            return Response({'Message':'Maggie Item Not Found'},status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response({'Message':'Something Went Wrong','Error':str(e)},status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        
# 
# /
# //////////////////////////////////////////////////////////////////////////////////////////////////////////////////