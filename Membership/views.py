from rest_framework.generics import ListAPIView, CreateAPIView, UpdateAPIView, RetrieveAPIView
from .models import Membership
from .serializers import MembershipSerializer


class ListMemberships(ListAPIView):
    queryset = Membership.objects.all()
    serializer_class = MembershipSerializer

    def get_queryset(self):
        """Optionally restricts the returned memberships to a given member,"""
        return Membership.objects.all()


class CreateMembership(CreateAPIView):
    queryset = Membership.objects.all()
    serializer_class = MembershipSerializer


class UpdateMembership(UpdateAPIView):
    queryset = Membership.objects.all()
    serializer_class = MembershipSerializer


class DetailMembership(RetrieveAPIView):
    queryset = Membership.objects.all()
    serializer_class = MembershipSerializer

    def get_queryset(self):
        """Optionally restricts the returned memberships to a given member,"""
        return Membership.objects.all()
