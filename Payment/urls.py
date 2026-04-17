from django.urls import path
from . import views

urlpatterns = [
    path("payments/", views.ListPayments.as_view(), name="list_payments"),
    path("payment/create/", views.CreatePayment.as_view(), name="create_payment"),
    path("payment/update/<int:pk>/", views.UpdatePayment.as_view(), name="update_payment"),
    path("payment/detail/<int:pk>/", views.DetailPayment.as_view(), name="detail_payment"),
]
