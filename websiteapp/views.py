from django.shortcuts import render
from django.http import HttpResponse
from django.http import HttpResponseRedirect
from websiteapp.models import Contact
from websiteapp.forms import NameForm , Contactform , NewsletterForm
from django.contrib import messages
# Create your views here.


def index_html(request):
    return render(request, "website/index.html")


def about_html(request):
    return render(request, "website/about.html")


def contact_view(request):
    if request.method == "POST":
        form = Contactform(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Email saved successfully!")
            # return HttpResponseRedirect("/")
        else:
            messages.error(request, "Please enter a valid email!")
    form = Contactform()

    context = {"form": form}  
    return render(request, "website/contact.html" , context )

def newsletter(request):
    if request.method == "POST":
        form = NewsletterForm(request.POST)
        if form.is_valid():
            form.save()

            messages.success(request, "Email saved successfully!")

            return HttpResponseRedirect("/")
        
    else:
            messages.error(request, "Please enter a valid email!")
            form = NewsletterForm()

    context = {"form": form}  
    return render(request, "website/contact.html" , context )


def elements_html(request):
    return render(request, "website/elements.html")




def test(request):
    if request.method == "POST":
        form = Contactform(request.POST)
        if form.is_valid():
            form.save()
            return HttpResponseRedirect("/")
    else:
            form = Contactform()

    context = {"form": form}
    return render(request, "test2.html", context)


