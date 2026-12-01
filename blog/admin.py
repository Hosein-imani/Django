from django.contrib import admin
from blog.models import Post , Category

# Register your models here.


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    date_hierarchy = "created_date"
    empty_value_display = "-empty-"
    list_display = ["id", "author" , "title", "counted_view" , "status" , "created_date" , "published_date"]
    list_filter = ('status' , "counted_view" , "author" )
    search_fields = ['title' , 'content']
    # ordering = ['-created_date']
    
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ["id", "name"]
    search_fields = ["name"]