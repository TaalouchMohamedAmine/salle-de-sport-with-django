from django.urls import path
from . import views

urlpatterns = [
    path("memberships/", views.ListMemberships.as_view(), name="list_memberships"),
    path("membership/create/", views.CreateMembership.as_view(), name="create_membership"),
    path("membership/update/<int:pk>/", views.UpdateMembership.as_view(), name="update_membership"),
    path("membership/detail/<int:pk>/", views.DetailMembership.as_view(), name="detail_membership"),
]
