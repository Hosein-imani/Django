from django.shortcuts import render
from django.http import HttpResponse 

# Create your views here.


def index_html(request):
    return render(request , 'website/index.html')

def about_html(request):
    return render(request , 'website/about.html')

def contact_html(request):
    return render(request , 'website/contact.html')

def elements_html(request):
    return render(request , 'website/elements.html')


