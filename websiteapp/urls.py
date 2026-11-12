from django.urls import path
from websiteapp.views import *

urlpatterns = [
    path('home/', home),
    path('about-view/', about_view),
    path('contact-view/', contact_view)
]