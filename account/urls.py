from django.urls import path
from . views import RegisterAPIView

urlpatterns=[
    path("regiter/",RegisterAPIView.as_view()),
]