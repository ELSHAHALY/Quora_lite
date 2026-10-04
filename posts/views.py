from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import redirect_to_login
from django.core.exceptions import PermissionDenied
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_http_methods
from comments.forms import CommentForm
from .forms import PostForm
from .models import Post


def home(request):
    posts = Post.objects.all().order_by("-created_at")

    return render(
        request,
        "home.html",
        {"posts": posts}
    )


@require_http_methods(["GET", "POST"])
def post_detail(request, pk):
    post = get_object_or_404(Post, pk=pk)
    comments = post.comments.all().order_by("created_at")
    form = CommentForm(request.POST if request.method == "POST" else None)

    if request.method == "POST":
        if not request.user.is_authenticated:
            return redirect_to_login(request.path)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.post = post
            comment.author = request.user
            comment.save()
            return redirect("post_detail", pk=post.pk)

    return render(request, "posts/post_detail.html", {
        "post": post,
        "comments": comments,
        "form": form,
    })


@login_required
@require_http_methods(["GET", "POST"])
def post_create(request):
    form = PostForm(request.POST if request.method == "POST" else None)
    if request.method == "POST" and form.is_valid():
        post = form.save(commit=False)
        post.author = request.user
        post.save()
        return redirect("post_detail", pk=post.pk)
    return render(request, "posts/post_form.html", {"form": form})


@login_required
@require_http_methods(["GET", "POST"])
def post_update(request, pk):
    post = get_object_or_404(Post, pk=pk)
    if post.author != request.user:
        raise PermissionDenied

    form = PostForm(
        request.POST if request.method == "POST" else None,
        instance=post,
    )
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("post_detail", pk=post.pk)
    return render(request, "posts/post_form.html", {"form": form, "post": post})


@login_required
@require_http_methods(["GET", "POST"])
def post_delete(request, pk):
    post = get_object_or_404(Post, pk=pk)
    if post.author != request.user:
        raise PermissionDenied

    if request.method == "POST":
        post.delete()
        return redirect("home")
    return render(request, "posts/post_confirm_delete.html", {"post": post})
