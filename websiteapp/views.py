from django.shortcuts import render
from django.http import HttpResponse 

# Create your views here.


def home(request):
    return HttpResponse("<h1> home page </h1>")

def about_view(request):
    return HttpResponse("<h1> about us </h1>")

def contact_view(request):
    return HttpResponse("<h1> contact us </h1>")

