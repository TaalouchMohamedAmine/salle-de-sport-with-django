from rest_framework.generics import ListAPIView, CreateAPIView, UpdateAPIView, RetrieveAPIView
from .models import Subscription
from .serializers import SubscriptionSerializer


class ListSubscriptions(ListAPIView):
    queryset = Subscription.objects.all()
    serializer_class = SubscriptionSerializer


class CreateSubscription(CreateAPIView):
    queryset = Subscription.objects.all()
    serializer_class = SubscriptionSerializer


class UpdateSubscription(UpdateAPIView):
    queryset = Subscription.objects.all()
    serializer_class = SubscriptionSerializer


class DetailSubscription(RetrieveAPIView):
    queryset = Subscription.objects.all()
    serializer_class = SubscriptionSerializer
