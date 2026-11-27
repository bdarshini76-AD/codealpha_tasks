
from django.urls import path
from . import views

urlpatterns = [

    # HOME PAGE
    path('', views.home, name='home'),

    # CREATE POST
    path('create-post/', views.create_post, name='create_post'),

    # LIKE POST
    path('like/<int:post_id>/', views.like_post, name='like_post'),

    # ADD COMMENT
    path('comment/<int:post_id>/', views.add_comment, name='add_comment'),

    # FOLLOW USER
    path('follow/<int:user_id>/', views.follow_user, name='follow_user'),

    # NOTIFICATIONS
    path('notifications/', views.notifications, name='notifications'),

    # MARK NOTIFICATION AS READ
    path(
        'notifications/read/<int:notification_id>/',
        views.mark_notification_read,
        name='mark_notification_read'
    ),

]
