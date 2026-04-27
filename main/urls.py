from django.urls import path # first import this
from . import views #then import views

urlpatterns = [
    path('', views.index, name = 'index')# then type the first URL
]