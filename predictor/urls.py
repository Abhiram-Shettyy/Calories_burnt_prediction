from django.urls import path
from .views import predict_calories

urlpatterns = [
    path("", predict_calories, name="predict"),
]
