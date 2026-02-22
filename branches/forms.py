from django import forms
from accounts.models import Profile
from .models import ManagerMessage


class BalanceUpdateForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['balance']


class MessageForm(forms.ModelForm):
    class Meta:
        model = ManagerMessage
        fields = ['message']
