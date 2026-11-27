
from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm

from .models import Profile


# USER REGISTRATION FORM
class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']


# EDIT PROFILE FORM
class ProfileForm(forms.ModelForm):

    class Meta:
        model = Profile
        fields = ['bio', 'profile_picture', 'location']

        widgets = {
            'bio': forms.Textarea(attrs={
                'placeholder': 'Write something about yourself...',
                'rows': 4
            }),

            'location': forms.TextInput(attrs={
                'placeholder': 'Enter your location'
            })
        }
