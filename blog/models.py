from django.db import models

# Create your models here.

class Post(models.Model):

    title = models.CharField(max_length=255)
    content = models.TextField()
    #author
    #image
    #tag
    #category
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
