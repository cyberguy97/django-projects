from django.shortcuts import render
from django.http import HttpResponse # 4. then type this

# Create your views here.
def index(request):# then you come to views and type this function
    return HttpResponse('<h1>Hey, Welcome</>')

