from django.urls import path
from .views import server_list,server_detail
from .views import device_list,device_detail


urlpatterns = [
    path('servers/', server_list),
    path('servers/<int:pk>/', server_detail),
    path('devices/', device_list),
    path('devices/<int:pk>/', device_detail), 
]