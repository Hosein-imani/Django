from django.contrib import admin
from websiteapp.models import Contact , Newsletter

# Register your models here.



@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    date_hierarchy = "created_date"
    empty_value_display = "-empty-"
    list_display = ["id", "name", "email" , "created_date" ]
    list_filter = ['email']
    search_fields = ['subject' , 'message' ]


@admin.register(Newsletter)
class NewsletterAdmin(admin.ModelAdmin):
    date_hierarchy = "created_date"
    empty_value_display = "-empty-"
    list_display = ["id", "email" , "created_date" ]
