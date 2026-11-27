
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User

from .models import Post, Like, Comment, Follow, Notification
from .forms import PostForm


# HOME PAGE
def home(request):
    posts = Post.objects.all().order_by('-created_at')

    following_ids = []

    if request.user.is_authenticated:
        following_ids = Follow.objects.filter(
            follower=request.user
        ).values_list('following_id', flat=True)

    return render(request, 'home.html', {
        'posts': posts,
        'following_ids': following_ids
    })


# CREATE POST
@login_required
def create_post(request):
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES)

        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            return redirect('home')

    else:
        form = PostForm()

    return render(request, 'create_post.html', {
        'form': form
    })


# LIKE / UNLIKE POST
@login_required
def like_post(request, post_id):
    post = get_object_or_404(Post, id=post_id)

    like = Like.objects.filter(
        user=request.user,
        post=post
    )

    if like.exists():
        like.delete()

    else:
        Like.objects.create(
            user=request.user,
            post=post
        )

        if request.user != post.author:
            Notification.objects.create(
                recipient=post.author,
                sender=request.user,
                notification_type='like',
                post=post,
                message=f"{request.user.username} liked your post"
            )

    return redirect('home')


# ADD COMMENT
@login_required
def add_comment(request, post_id):
    post = get_object_or_404(Post, id=post_id)

    if request.method == 'POST':
        content = request.POST.get('content', '').strip()

        if content:
            Comment.objects.create(
                user=request.user,
                post=post,
                content=content
            )

            if request.user != post.author:
                Notification.objects.create(
                    recipient=post.author,
                    sender=request.user,
                    notification_type='comment',
                    post=post,
                    message=f"{request.user.username} commented on your post"
                )

    return redirect('home')


# FOLLOW / UNFOLLOW USER
@login_required
def follow_user(request, user_id):
    target_user = get_object_or_404(User, id=user_id)

    if request.user != target_user:

        follow = Follow.objects.filter(
            follower=request.user,
            following=target_user
        )

        if follow.exists():
            follow.delete()

        else:
            Follow.objects.create(
                follower=request.user,
                following=target_user
            )

            Notification.objects.create(
                recipient=target_user,
                sender=request.user,
                notification_type='follow',
                message=f"{request.user.username} started following you"
            )

    return redirect('home')


# NOTIFICATIONS PAGE
@login_required
def notifications(request):

    user_notifications = Notification.objects.filter(
        recipient=request.user
    ).order_by('-created_at')

    unread_count = user_notifications.filter(
        is_read=False
    ).count()

    return render(request, 'notifications.html', {
        'notifications': user_notifications,
        'unread_count': unread_count
    })


# MARK NOTIFICATION AS READ
@login_required
def mark_notification_read(request, notification_id):

    notification = get_object_or_404(
        Notification,
        id=notification_id,
        recipient=request.user
    )

    notification.is_read = True
    notification.save()

    return redirect('notifications')
