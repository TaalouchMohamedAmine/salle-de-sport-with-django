from rest_framework.generics import ListAPIView, CreateAPIView, UpdateAPIView, RetrieveAPIView
from .models import Member
from .serializers import MemberSerializer

class ListMembers(ListAPIView):
    queryset = Member.objects.all()
    serializer_class = MemberSerializer

    def get_queryset(self):
        """Optionally restricts the returned members to a given full_name,"""
        return Member.objects.all()

class CreateMember(CreateAPIView):
    queryset = Member.objects.all()
    serializer_class = MemberSerializer


class UpdateMember(UpdateAPIView):
    queryset = Member.objects.all()
    serializer_class = MemberSerializer

class DetailMember(RetrieveAPIView):
    queryset = Member.objects.all()
    serializer_class = MemberSerializer

    def get_queryset(self):
        """Optionally restricts the returned members to a given full_name,"""
        return Member.objects.all()