from django.shortcuts import render, get_object_or_404
from blog.models import Post, Category, User
from django.db.models import Q
from django.core.paginator import Paginator , EmptyPage, PageNotAnInteger

# Create your views here.


def blog_view(request, **kwargs):
    posts = Post.objects.filter(status=1)

    if kwargs.get("author_name") is not None:
        posts = posts.filter(author__username=kwargs["author_name"])

    if kwargs.get("cat_name") is not None:
        posts = posts.filter(category__name=kwargs["cat_name"])

    posts = Paginator(posts , 3)

    try:
        page_number = request.GET.get("page")
        posts = posts.get_page(page_number)

    except PageNotAnInteger:
        # if page is not an integer, deliver the first page
        posts = posts.get_page(1)
    except EmptyPage:
        # if page is not an integer, deliver the first page
        posts = posts.get_page(1)


    context = {"posts": posts}

    return render(request, "blog/blog-home.html", context)


def blog_single(request, pid):
    posts = Post.objects.filter(status=1)  # just show the only posts status is 1
    post = get_object_or_404(posts, id=pid)
    context = {"post": post}
    return render(request, "blog/blog-single.html", context)


def blog_search(request):

    posts = Post.objects.filter(status=1)
    if request.method == "GET":
        # print(request.GET.get('s'))
        if s := request.GET.get("s"):
            posts = posts.filter(Q(title__icontains=s) | Q(content__icontains=s))

    context = {"posts": posts}
    return render(request, "blog/blog-home.html", context)


def test(request):
    return render(request, "test.html")


# blog_view ادغام شد با
# def blog_category(request , cat_name):
#     posts = Post.objects.filter(status=1)
#     posts = posts.filter(category__name = cat_name)
#     context = {'posts':posts}
#     return render(request , 'blog/blog-home.html' , context)
