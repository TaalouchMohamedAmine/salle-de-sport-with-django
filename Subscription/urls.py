from django.urls import path
from . import views

urlpatterns = [
    path("subscriptions/", views.ListSubscriptions.as_view(), name="list_subscriptions"),
    path("subscription/create/", views.CreateSubscription.as_view(), name="create_subscription"),
    path("subscription/update/<int:pk>/", views.UpdateSubscription.as_view(), name="update_subscription"),
    path("subscription/detail/<int:pk>/", views.DetailSubscription.as_view(), name="detail_subscription"),
]
