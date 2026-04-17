from django.urls import path
from . import views
urlpatterns = [
    path('members/', views.ListMembers, name='list_members'),
    path('member/create/', views.CreateMember, name='create_member'),
    path('member/update/<int:pk>/', views.UpdateMember, name='update_member'),
    path('member/detail/<int:pk>/', views.DetailMember, name='detail_member'),
    
]