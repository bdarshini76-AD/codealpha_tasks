
from django.urls import path
from . import views

urlpatterns = [
    path('', views.inbox, name='inbox'),
    path('conversation/<str:username>/', views.conversation, name='conversation'),
]
