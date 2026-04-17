from rest_framework import serializers
from .models import Payment


class PaymentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Payment
        fields = [
            "id",
            "member",
            "membership",
            "amount",
            "payment_method",
            "payment_date",
        ]
