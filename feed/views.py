from django.shortcuts import render,redirect,get_object_or_404
from django.contrib.auth.decorators import login_required
# Create your views here.
from .models import Feed_Post
from .forms import PostForm,CommentForm
from django.db.models import Count
from .models import Feed_Post, Like

@login_required
def feed_page(request):
    posts = Feed_Post.objects.annotate(
        comment_count=Count('comments'),
        like_count=Count('likes')
    ).order_by('-created_at')

    return render(request, 'feed_page.html', {'posts': posts})


@login_required
def create_post(request):
    if request.method == "POST":
        form = PostForm(request.POST,request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            form.save()
            return redirect('feed:feed_page')
    else:
        form = PostForm()
    return render(request,'create_post.html',{'form':form})


@login_required
def edit_post(request,id):
    post = get_object_or_404(Feed_Post,id=id)
    if request.method == "POST":
        form = PostForm(request.POST, instance=post)
        if form.is_valid():
            form.save()
            return redirect("feed:feed_page")
    else:
        form = PostForm(instance=post)

    return render(request, "edit_post.html", {"form": form})


@login_required
def delete_post(request, id):
    post = get_object_or_404(Feed_Post, id=id)

    # 🔒 Permission check
   

    if request.method == "POST":
        post.delete()
    return redirect("feed:feed_page")




def post_detail(request, id):
    post = get_object_or_404(Feed_Post, id=id)
    comments = post.comments.all().order_by('-created_at')

    if request.method == "POST":
        if not request.user.is_authenticated:
            return redirect('accounts:login')
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.post = post                
            comment.user = request.user       
            comment.save()                
            return redirect('feed:post_detail', id=post.id)
    else:
        form = CommentForm()

    return render(request, 'post_detail.html', {
        'post': post,
        'comments': comments,
        'form': form
    })

   

@login_required
def toggle_like(request, post_id):
    post = get_object_or_404(Feed_Post, id=post_id)

    like, created = Like.objects.get_or_create(
        post=post,
        user=request.user
    )

    if not created:
        # User already liked → unlike
        like.delete()

    return redirect(request.META.get('HTTP_REFERER', 'feed:feed_page'))



def my_posts(request):
    posts = Feed_Post.objects.filter(author=request.user).order_by('-created_at')
    return render(request,'my_posts.html',{'posts':posts})