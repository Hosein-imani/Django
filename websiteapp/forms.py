from django import forms


class NameForm(forms.Form):
    name = forms.CharField( max_length=100)
    subject = forms.CharField(max_length=100)
    message = forms.CharField(widget=forms.Textarea)
    contact_email = forms.EmailField()