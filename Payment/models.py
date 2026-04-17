from django.db import models

# Create your models here.
from django.db import models

class Payment(models.Model):
    PAYMENT_METHODS = [
        ("CASH", "Espèces"),
        ("CARD", "Carte"),
    ]

    member = models.ForeignKey(
           'Member.Member',
        on_delete=models.CASCADE,
        related_name="payments"
    )
    membership = models.ForeignKey(
           'Membership.Membership',
        on_delete=models.CASCADE,
        related_name="payments"
    )
    amount = models.DecimalField(max_digits=8, decimal_places=2)
    payment_method = models.CharField(max_length=10, choices=PAYMENT_METHODS)
    payment_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.member} - {self.amount}"
