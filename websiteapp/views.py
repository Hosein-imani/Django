from django.shortcuts import render
from django.http import HttpResponse 
from websiteapp.models import Contact
# Create your views here.


def index_html(request):
    return render(request , 'website/index.html')

def about_html(request):
    return render(request , 'website/about.html')

def contact_html(request):
    return render(request , 'website/contact.html')

def elements_html(request):
    return render(request , 'website/elements.html')

def test(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        c = Contact 
        c.name = name
        c.save
        print(request.POST.get('name'))
    elif request.method == 'GET':
        print(request.GET.get('name'))

    return render(request, "test2.html")


