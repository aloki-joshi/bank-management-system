from django.db import models
from django.contrib.auth.models import User
from branches.models import Branch


class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    role = models.CharField(
        max_length=10,
        choices=(
            ('admin', 'Admin'),
            ('manager', 'Manager'),
            ('customer', 'Customer'),
        )
    )
    branch = models.ForeignKey(
        Branch,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )
    balance = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    profile_pic = models.ImageField(
        upload_to="profile_pics/",
        default="profile_pics/default.png",
        blank=True
    )
    disable_request = models.BooleanField(default=False)  # 👈 NEW
    is_disabled = models.BooleanField(default=False)   # 🔥 NEW

    def __str__(self):
        return f"{self.user.username} Profile"


class Account(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE)

    account_number = models.CharField(max_length=12, unique=True)
    balance = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.user.username} - {self.branch.name} - {self.account_number}"
