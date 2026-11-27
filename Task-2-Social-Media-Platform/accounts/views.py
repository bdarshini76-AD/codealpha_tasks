
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required

from .forms import RegisterForm, ProfileForm
from .models import Profile
from posts.models import Post, Follow


# USER REGISTRATION
def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)

        if form.is_valid():
            user = form.save()
            Profile.objects.create(user=user)
            login(request, user)
            return redirect('home')

    else:
        form = RegisterForm()

    return render(request, 'register.html', {
        'form': form
    })


# USER PROFILE PAGE
@login_required
def profile_view(request, username):
    profile_user = get_object_or_404(
        User,
        username=username
    )

    profile, created = Profile.objects.get_or_create(
        user=profile_user
    )

    posts = Post.objects.filter(
        author=profile_user
    ).order_by('-created_at')

    followers_count = Follow.objects.filter(
        following=profile_user
    ).count()

    following_count = Follow.objects.filter(
        follower=profile_user
    ).count()

    is_following = Follow.objects.filter(
        follower=request.user,
        following=profile_user
    ).exists()

    return render(request, 'profile.html', {
        'profile_user': profile_user,
        'profile': profile,
        'posts': posts,
        'followers_count': followers_count,
        'following_count': following_count,
        'is_following': is_following
    })


# EDIT USER PROFILE
@login_required
def edit_profile(request):
    profile, created = Profile.objects.get_or_create(
        user=request.user
    )

    if request.method == 'POST':
        form = ProfileForm(
            request.POST,
            request.FILES,
            instance=profile
        )

        if form.is_valid():
            form.save()
            return redirect(
                'profile',
                username=request.user.username
            )

    else:
        form = ProfileForm(instance=profile)

    return render(request, 'edit_profile.html', {
        'form': form
    })


# VIEW FOLLOWERS
@login_required
def followers_view(request, username):
    profile_user = get_object_or_404(
        User,
        username=username
    )

    followers = User.objects.filter(
        id__in=Follow.objects.filter(
            following=profile_user
        ).values_list('follower_id', flat=True)
    )

    return render(request, 'followers.html', {
        'profile_user': profile_user,
        'people': followers
    })


# VIEW FOLLOWING
@login_required
def following_view(request, username):
    profile_user = get_object_or_404(
        User,
        username=username
    )

    following = User.objects.filter(
        id__in=Follow.objects.filter(
            follower=profile_user
        ).values_list('following_id', flat=True)
    )

    return render(request, 'following.html', {
        'profile_user': profile_user,
        'people': following
    })
