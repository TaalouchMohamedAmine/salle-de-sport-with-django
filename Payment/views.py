from rest_framework.generics import ListAPIView, CreateAPIView, UpdateAPIView, RetrieveAPIView
from .models import Payment
from .serializers import PaymentSerializer


class ListPayments(ListAPIView):
    queryset = Payment.objects.all()
    serializer_class = PaymentSerializer


class CreatePayment(CreateAPIView):
    queryset = Payment.objects.all()
    serializer_class = PaymentSerializer


class UpdatePayment(UpdateAPIView):
    queryset = Payment.objects.all()
    serializer_class = PaymentSerializer


class DetailPayment(RetrieveAPIView):
    queryset = Payment.objects.all()
    serializer_class = PaymentSerializer
