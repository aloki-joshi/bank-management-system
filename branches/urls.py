from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/admin/', views.admin_dash, name='admin_dash'),
    path('dashboard/manager/', views.manager_dash, name='manager_dash'),
    path('redirect/', views.branch_redirect, name='branch_redirect'),
    path('manager/edit-balance/<int:profile_id>/', views.edit_balance, name='edit_balance'),
    path("customer/send-message/", views.send_message_to_manager,name="send_message_to_manager"),
    path("manager/reply/<int:user_id>/",views.reply_to_customer,name="reply_to_customer"),
    
]
