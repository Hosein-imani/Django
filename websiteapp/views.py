from django.shortcuts import render
from django.http import HttpResponse
from django.http import HttpResponseRedirect
from websiteapp.models import Contact
from websiteapp.forms import NameForm

# Create your views here.


def index_html(request):
    return render(request, "website/index.html")


def about_html(request):
    return render(request, "website/about.html")


def contact_html(request):
    return render(request, "website/contact.html")


def elements_html(request):
    return render(request, "website/elements.html")


def test(request):
    if request.method == "POST":
        form = NameForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data["name"]
            subject = form.cleaned_data["subject"]
            message = form.cleaned_data["message"]
            contact_email = form.cleaned_data["contact_email"]
            print(name , subject , message , contact_email )
            return HttpResponse("/thanks/")
    else:
            form = NameForm()
            
    context = {"form": form}
    return render(request, "test2.html", context)


