from django.db import models


# Create your models here.
class Membership(models.Model):
    member = models.ForeignKey(
        'Member.Member',
        on_delete=models.CASCADE,
        related_name="memberships"
    )
    subscription = models.ForeignKey(
        'Subscription.Subscription',
        on_delete=models.CASCADE,
        related_name="memberships"
    )
    start_date = models.DateField()
    end_date = models.DateField()
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.member} - {self.subscription}"
