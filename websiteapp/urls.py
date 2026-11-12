from django.urls import path
from websiteapp.views import *

urlpatterns = [
    path('', index_html),
    path('about-html/', about_html),
    path('contact-html/', contact_html)
]