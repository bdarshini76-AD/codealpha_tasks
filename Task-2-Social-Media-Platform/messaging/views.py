
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.db.models import Q

from .models import Message


# INBOX PAGE
@login_required
def inbox(request):

    users = User.objects.exclude(
        id=request.user.id
    ).order_by('username')

    return render(request, 'messaging/inbox.html', {
        'users': users
    })


# PRIVATE CONVERSATION
@login_required
def conversation(request, username):

    other_user = get_object_or_404(
        User,
        username=username
    )

    if other_user == request.user:
        return redirect('inbox')

    # SEND MESSAGE
    if request.method == 'POST':

        content = request.POST.get('content', '').strip()

        if content:
            Message.objects.create(
                sender=request.user,
                receiver=other_user,
                content=content
            )

        return redirect('conversation', username=username)

    # FETCH CONVERSATION MESSAGES
    messages = Message.objects.filter(
        Q(sender=request.user, receiver=other_user) |
        Q(sender=other_user, receiver=request.user)
    ).order_by('created_at')

    # MARK RECEIVED MESSAGES AS READ
    Message.objects.filter(
        sender=other_user,
        receiver=request.user,
        is_read=False
    ).update(is_read=True)

    return render(request, 'messaging/conversation.html', {
        'other_user': other_user,
        'messages': messages
    })
