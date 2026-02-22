from django.urls import path
from . import views



urlpatterns = [
    path('customer/statements/', views.statement_list, name="my_statement"),
    path('customer/statements/download/', views.download_statement, name="download_statement"),
]