from django.db import models
from django.contrib.auth.models import User 

# Create your models here.

class Category(models.Model):
   
    name = models.CharField(max_length=100)
    

    def __str__ (self):
        return self.name

class Post(models.Model):

    title = models.CharField(max_length=255)
    content = models.TextField(Category)
    author = models.ForeignKey(User , on_delete=models.SET_NULL ,null=True) # foreignkey
    image = models.ImageField(upload_to="blog/" , default="blog/default.jpg")
    #tag
    category = models.ManyToManyField(Category ,  related_name='posts')
    counted_view = models.IntegerField(default=0)
    status = models.BooleanField(default=False)
    created_date = models.DateTimeField(auto_now_add=True)
    update_date = models.DateTimeField(auto_now=True)
    published_date = models.DateTimeField(null=True)

    # دستوراتی که به صورت عمومی منتشر بشن چه تو اکسپورت و ایمپورت 
    class meta:
        ordering = ['-created_date']

    def __str__ (self):
        return f"ID: ({self.id}) | Title: {self.title}"

# ازمایشی برای تست خلاصه کردن محتوای پست در صفحه 
    # def snippets (self):
    #     return self.content[:100] + "...."