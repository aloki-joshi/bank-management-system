from django.db import models
from django.contrib.auth.models import User

class Statement(models.Model):
    TRANSACTION_TYPES = (
        ("credit", "Credit"),
        ("debit", "Debit"),
    )

    user = models.ForeignKey(User, on_delete=models.CASCADE)

    transaction_type = models.CharField(max_length=10, choices=TRANSACTION_TYPES)

    amount = models.DecimalField(max_digits=10, decimal_places=2)

    created_at = models.DateTimeField(auto_now_add=True)
    balance_after = models.DecimalField(max_digits=10, decimal_places=2, null=True)


    # Which manager updated
    updated_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        related_name="approved_statements"
    )

    def __str__(self):
        return f"{self.user.username} - {self.transaction_type} - {self.amount}"
