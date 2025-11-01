from django.contrib import admin
from django.urls import path,include
from .views import MaggieItemUpdateData,MaggieItemViewSet,MaggieItemDetailViewSet,MaggieItemDeleteViewSet

urlpatterns = [
    path('Maggie_ItemUpdate_Data/',MaggieItemUpdateData.as_view(),name='Maggie-ItemUpdate-Data'),
    path('Maggie_ItemView_Set/',MaggieItemViewSet.as_view(),name='Maggie-ItemView-Set'),
    path('Maggie_ItemDetail_ViewSet/<int:pk>/',MaggieItemDetailViewSet.as_view(),name='Maggie-ItemDetail-ViewSet'),
    path('Maggie_ItemDelete_ViewSet/<int:pk>/',MaggieItemDeleteViewSet.as_view(),name='Maggie-ItemDelete-ViewSet'), 

]