from rest_framework import serializers
from .models import Membership


class MembershipSerializer(serializers.ModelSerializer):
    class Meta:
        model = Membership
        fields = [
            "id",
            "member",
            "subscription",
            "start_date",
            "end_date",
            "is_active",
        ]
