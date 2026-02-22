from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import AuthenticationForm
from .models import Profile
from .models import Profile, Account
import random


class RegisterForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = User
        fields = ['username', 'email', 'password']

    # 🔥 IMPORTANT: username unique validation remove
    def clean_username(self):
        return self.cleaned_data['username']

    def save(self, commit=True):
        username = self.cleaned_data['username']
        email = self.cleaned_data['email']
        password = self.cleaned_data['password']

        # ✅ get or create user
        user, created = User.objects.get_or_create(
            username=username,
            defaults={'email': email}
        )

        # 🔐 set password only if new user
        if created:
            user.set_password(password)
            user.save()

        # ✅ profile ensure
        Profile.objects.get_or_create(
            user=user,
            defaults={'role': 'customer'}
        )

        return user


class LoginForm(AuthenticationForm):
    username = forms.CharField(widget=forms.TextInput())
    password = forms.CharField(widget=forms.PasswordInput())


class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['role', 'branch']



class ProfilePicForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['profile_pic']

