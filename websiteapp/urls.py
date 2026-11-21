from django.urls import path
from websiteapp.views import *

urlpatterns = [
    path('', index_html),
    path('about/', about_html),
    path('contact/', contact_html),
    path('elements/', elements_html),
]