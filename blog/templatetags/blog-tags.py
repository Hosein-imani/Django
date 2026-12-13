from django import template
from blog.models import Post , Category
from django.db.models import Count, Q
register = template.Library()


@register.simple_tag(name = "posts")
def function():
    posts = Post.objects.filter(status = 1)
    return posts



@register.filter
def snippet (value , arg = 20 ):
    return value[:arg] +  "...."


@register.inclusion_tag('blog/blog-lastposts.html')
def lastposts(arg=4):
    posts = Post.objects.filter(status = 1).order_by('published_date')[:arg]
    return {'posts':posts}


@register.inclusion_tag('blog/blog-category.html')
def postcategories():

    categories = Category.objects.annotate(
        count=Count('posts', filter=Q(posts__status=1))
    ).values('name', 'count')

    return {'categories': categories}

# اینجوری هم میشه نوشتش 
# @register.inclusion_tag('blog/blog-category.html')
# def postcategories():

#     posts = Post.objects.filter(status = 1)
#     categories = Category.objects.all()
#     cat_dict = {}
#     for name in categories:
#         cat_dict[name] = posts.filter(category=name).count()

   
#     return {'categories': cat_dict}

