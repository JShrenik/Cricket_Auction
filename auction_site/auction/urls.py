from django.urls import path
from .views import auction_home

urlpatterns = [
    path("", auction_home, name="auction_home"),
]
