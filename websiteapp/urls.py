from django.urls import path
from websiteapp.views import *

app_name = 'websiteapp'

urlpatterns = [
    path('', index_html , name='index'),
    path('about', about_html , name='about'),
    path('contact', contact_view , name='contact'),
    path('elements/', elements_html , name='elements'),
    path( 'test/' , test , name='test'),
    path( 'newsletter/' , newsletter , name='newsletter' )
]