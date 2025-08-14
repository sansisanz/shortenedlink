from django.urls import path
from urlapp import views

urlpatterns = [
    path('',views.index,name="index"),
    path('create/',views.add,name="create"),
    path('<str:pk>',views.shorten,name="shorten"),
]