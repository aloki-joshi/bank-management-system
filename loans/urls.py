from django.urls import path
from . import views

urlpatterns = [
    path('', views.loan_home, name="loan_home"),
]
