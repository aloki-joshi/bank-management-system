from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    path('register/', views.register, name='register'),
    path('login/', views.login, name='login'),

    path('customer/dashboard/', views.customer_dash, name='customer_dashboard'),

    path('profile/edit/', views.profile_edit, name='profile_edit'),
    path('logout/', views.logout_page, name='logout'),
    path('dashboard/',views.dashboard,name='dashboard'),
    path('edit-profile-pic/',views.edit_profile_pic, name='edit_profile_pic'),
    path('request-disable-account/',views.request_disable_account,name='request_disable_account'),
    path('approve-disable/<int:profile_id>/', views.approve_disable_customer, name='approve_disable_customer'),
    
]
