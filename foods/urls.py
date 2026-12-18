
from django.urls import path
from . import views

urlpatterns = [
    path('', views.food_list, name='food_list'),
    path('add/', views.food_create, name='food_create'),
    path('details/<int:pk>/', views.food_details, name='food_details'),
    path('edit/<int:pk>/', views.food_update, name='food_update'),
    path('delete/<int:pk>/', views.food_delete, name='food_delete'),
]
