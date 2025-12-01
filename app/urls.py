from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name = "home"),
    path('add_element/', views.add_items, name = "add_items"),
    path('edit/ <int:id>',  views.edit_item, name = "edit_item")
]