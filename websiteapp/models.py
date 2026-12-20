from django.db import models

# Create your models here.

class Contact(models.Model):

    name = models.CharField(max_length=255)
    subject = models.CharField(max_length=255)
    email =models.EmailField()
    message = models.TextField()
    created_date = models.DateTimeField(auto_now_add=True)
    update_date = models.DateTimeField(auto_now=True)

class Newsletter(models.Model):

    email =models.EmailField()
    created_date = models.DateTimeField(auto_now_add=True)



    # دستوراتی که به صورت عمومی منتشر بشن چه تو اکسپورت و ایمپورت 
    class meta:
        ordering = ['-created_date']

    def __str__ (self):
        return f"ID: ({self.id})"