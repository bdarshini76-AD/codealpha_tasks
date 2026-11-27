
from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [

    # REGISTRATION
    path(
        'register/',
        views.register_view,
        name='register'
    ),

    # LOGIN
    path(
        'login/',
        auth_views.LoginView.as_view(
            template_name='login.html'
        ),
        name='login'
    ),

    # LOGOUT
    path(
        'logout/',
        auth_views.LogoutView.as_view(),
        name='logout'
    ),

    # USER PROFILE
    path(
        'profile/<str:username>/',
        views.profile_view,
        name='profile'
    ),

    # EDIT PROFILE
    path(
        'edit-profile/',
        views.edit_profile,
        name='edit_profile'
    ),

    # FOLLOWERS LIST
    path(
        'profile/<str:username>/followers/',
        views.followers_view,
        name='followers'
    ),

    # FOLLOWING LIST
    path(
        'profile/<str:username>/following/',
        views.following_view,
        name='following'
    ),

]
