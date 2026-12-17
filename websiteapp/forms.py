from django import forms
from websiteapp.models import Contact
from django.forms import ModelForm

class NameForm(forms.Form):
    name = forms.CharField( max_length=100)
    subject = forms.CharField(max_length=100)
    message = forms.CharField(widget=forms.Textarea)
    contact_email = forms.EmailField()

class Contactform(ModelForm):

    class Meta:
        model = Contact
        fields = ["name", "subject", "email" ,"message" ]