from django.urls import path
from . import views

app_name = 'order'

urlpatterns = [
    path('', views.order_list, name='order_list'),
    path('add-to-order/', views.add_to_order, name='add_to_order'),
]
